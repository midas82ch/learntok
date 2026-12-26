"""LT-012. Die Projektleitung entscheidet über unveränderliche Fassungen."""

import json
import os
import re
import sqlite3
import sys
from contextlib import closing
from datetime import UTC, datetime
from pathlib import Path
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
DATABASE = Path("/var/lib/learntok-katalog/katalog.sqlite3")
FIELDS = {"titel", "zielgruppe", "ziel", "voraussetzung", "ablauf", "grenze", "impuls"}
REVIEW = {"befund", "gegenbefund", "gewichtung", "unsicherheit", "erwartung"}
SCOPES = ("test", "einsatz")
OWNER = "ubuntu"


class Conflict(Exception):
    """Der geprüfte Stand ist veraltet oder passt nicht zur Aktion."""


def now():
    return datetime.now(UTC).isoformat(timespec="milliseconds")


def texts(value, fields):
    return isinstance(value, dict) and all(
        isinstance(value.get(k), str) and value[k].strip() for k in fields
    )


def complete(item):
    if not texts(item, FIELDS) or set(item) != FIELDS | {
        "id",
        "erstfassung",
        "bericht",
        "quellen",
    }:
        return False
    if not texts(item["bericht"], REVIEW) or set(item["bericht"]) != REVIEW:
        return False
    if not isinstance(item["quellen"], list) or not item["quellen"]:
        return False
    for source in item["quellen"]:
        if not texts(source, {"titel", "url"}) or set(source) != {"titel", "url"}:
            return False
        link = urlsplit(source["url"])
        if link.scheme != "https" or not link.hostname or link.username is not None:
            return False
    return (
        isinstance(item["id"], str)
        and bool(re.fullmatch(r"M[0-9]{2,}", item["id"]))
        and type(item["erstfassung"]) is int
        and item["erstfassung"] > 0
        and item["zielgruppe"] == "12 bis 20 Jahre"
    )


def connect(path, *, write=False):
    db = sqlite3.connect(
        path.resolve().as_uri() + ("?mode=rw" if write else "?mode=ro"), uri=True, timeout=4
    )
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys=ON")
    return db


def latest(db, mid):
    return db.execute(
        "SELECT * FROM fassungen WHERE methode=? ORDER BY fassung DESC LIMIT 1", (mid,)
    ).fetchone()


def install(path, source):
    """Nur beim Einspielen der geprüften Katalogdatei. Kein Web-Endpunkt."""
    if (
        set(source) != {"format", "methoden"}
        or source["format"] != 1
        or not isinstance(source["methoden"], list)
    ):
        raise ValueError("Katalogformat")
    items = source["methoden"]
    if not items or not all(complete(m) for m in items):
        raise ValueError("Unvollständiger Eintrag")
    ids = {m["id"] for m in items}
    if len(ids) != len(items):
        raise ValueError("Doppelte ID")
    with closing(sqlite3.connect(path)) as db, db:
        db.row_factory = sqlite3.Row
        db.executescript((HERE / "schema.sql").read_text(encoding="utf-8"))
        db.execute("BEGIN IMMEDIATE")
        if any(
            row[0] not in ids for row in db.execute("SELECT DISTINCT methode FROM fassungen")
        ):
            raise ValueError("Bestehende Methode fehlt. Rücknahme im Backend durchführen.")
        for item in items:
            previous = latest(db, item["id"])
            body = json.dumps(item, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
            version = item["erstfassung"]
            if previous:
                if previous["inhalt"] == body:
                    continue
                if json.loads(previous["inhalt"])["erstfassung"] != version:
                    raise ValueError("Erstfassung ist unveränderlich")
                version = previous["fassung"] + 1
            db.execute(
                "INSERT INTO fassungen VALUES (?,?,?,?)", (item["id"], version, body, now())
            )


def state(db, mid, version, scope):
    row = db.execute(
        """SELECT nr,entscheid,zeit_utc,verantwortlich FROM entscheidungen
        WHERE methode=? AND fassung=? AND bereich=? ORDER BY nr DESC LIMIT 1""",
        (mid, version, scope),
    ).fetchone()
    return dict(row) if row else {"nr": 0, "entscheid": "gesperrt"}


def overview(db):
    result = []
    for row in db.execute("SELECT * FROM fassungen ORDER BY methode, fassung DESC"):
        mid, version = row["methode"], row["fassung"]
        item = json.loads(row["inhalt"])
        if not complete(item) or item["id"] != mid:
            raise Conflict
        history = [
            dict(e)
            for e in db.execute(
                """SELECT nr,bereich,entscheid,verantwortlich,zeit_utc
            FROM entscheidungen WHERE methode=? AND fassung=? ORDER BY nr DESC""",
                (mid, version),
            )
        ]
        result.append(
            {
                **item,
                "fassung": version,
                "seit": row["angelegt_utc"],
                "aktuell": version == latest(db, mid)["fassung"],
                "status": {s: state(db, mid, version, s) for s in SCOPES},
                "verlauf": history,
            }
        )
    return {"fassungen": result}


def decide(db, data, actor):
    keys = {"id", "fassung", "bereich", "entscheid", "stand"}
    if set(data) != keys or type(data["fassung"]) is not int or type(data["stand"]) is not int:
        raise ValueError
    mid, version, scope = data["id"], data["fassung"], data["bereich"]
    if not isinstance(mid, str) or scope not in SCOPES:
        raise ValueError
    current = latest(db, mid)
    if not current or current["fassung"] != version:
        raise Conflict
    item = json.loads(current["inhalt"])
    if not complete(item) or item["id"] != mid:
        raise Conflict
    old = state(db, mid, version, scope)
    allowed = "zurueckgezogen" if old["entscheid"] == "freigegeben" else "freigegeben"
    if data["stand"] != old["nr"] or data["entscheid"] != allowed:
        raise Conflict
    db.execute(
        """INSERT INTO entscheidungen
        (methode,fassung,bereich,entscheid,verantwortlich,zeit_utc) VALUES (?,?,?,?,?,?)""",
        (mid, version, scope, allowed, actor, now()),
    )


def manage(path, request, *, user):
    # Der Benutzer kommt ausschliesslich aus dem privilegierten SSH-Aufruf.
    if user != OWNER:
        raise PermissionError
    if not isinstance(request, dict) or set(request) not in ({"lesen"}, {"entscheiden"}):
        raise ValueError
    writing = "entscheiden" in request
    with closing(connect(path, write=writing)) as db, db:
        db.execute("BEGIN IMMEDIATE" if writing else "BEGIN")
        if writing:
            if not isinstance(request["entscheiden"], dict):
                raise ValueError
            decide(db, request["entscheiden"], user)
        elif request["lesen"] is not True:
            raise ValueError
        return overview(db)


def approved(db, mid, version, *, fictional):
    """Innerhalb eines einzigen Lesestandes prüfen, einschliesslich Entscheidnummer."""
    if type(fictional) is not bool or type(version) is not int or not isinstance(mid, str):
        return None
    row = latest(db, mid)
    if not row or row["fassung"] != version:
        return None
    decision = state(db, mid, version, "test" if fictional else "einsatz")
    if (
        decision["entscheid"] != "freigegeben"
        or decision["verantwortlich"] != OWNER
        or not decision["zeit_utc"]
    ):
        return None
    item = json.loads(row["inhalt"])
    if not complete(item) or item["id"] != mid:
        return None
    return item, decision["nr"]


def released(path, mid, version, *, fictional=False):
    """Direkt vor einer Ausgabe erneut lesen. Passung und Zustimmung prüft LT-011."""
    if type(version) is not int or type(fictional) is not bool or not isinstance(mid, str):
        return None
    try:
        with closing(connect(path)) as db, db:
            db.execute("BEGIN")
            result = approved(db, mid, version, fictional=fictional)
            if result is None:
                return None
            item, _ = result
            return {
                key: item[key] for key in ("id", "ziel", "voraussetzung", "grenze", "impuls")
            } | {"fassung": version}
    except (OSError, sqlite3.Error, ValueError, TypeError, KeyError):
        return None


def main():
    import pwd

    os.umask(0o077)
    if (
        pwd.getpwuid(os.geteuid()).pw_name != "learntok-katalog"
        or os.environ.get("SUDO_USER") != OWNER
    ):
        raise PermissionError
    if sys.argv[1:] == ["einspielen"]:
        install(DATABASE, json.loads((HERE / "methoden.json").read_text(encoding="utf-8")))
        return
    if sys.argv[1:] != ["verwaltung"]:
        raise PermissionError
    data = json.loads(sys.stdin.buffer.read(4097))
    result = manage(DATABASE, data, user=os.environ["SUDO_USER"])
    print(json.dumps(result))


if __name__ == "__main__":
    try:
        main()
    except PermissionError:
        sys.exit(43)
    except Conflict:
        sys.exit(49)
    except (ValueError, TypeError, KeyError, OverflowError, RecursionError):
        sys.exit(40)
    except (OSError, sqlite3.Error):
        sys.exit(50)
