"""LT-012 · Einweg-Lesezugang ohne Verwaltungsprotokoll und ohne API-Schlüssel."""

import json
import socket
from contextlib import closing
from pathlib import Path

from katalog import catalog

SOCKET = "/run/learntok-freigaben.sock"
ROOT = Path(__file__).resolve().parents[1]
# Nur redaktionell geprüfte Wortlaute. Eine neue Fassung braucht auch eine Ausgabeprüfung.
IMPULSES = {
    "M01/3": "Was fällt dir noch ein, wenn du das Blatt kurz umdrehst?",
    "M02/3": "Wann könntest du bis dahin an zwei verschiedenen Tagen üben?",
    "M04/3": "Wie hängen die beiden Stellen für dich zusammen?",
    "M08/3": "Was ist dir heute bei deiner Wahl am wichtigsten?",
    "M10/3": "Was hast du bei beiden Versuchen ähnlich gemacht?",
}


def snapshot(path, *, fictional):
    """Nur aktuelle, vollständige und unveränderte Profile, keine Verlaufsdaten."""
    source = json.loads((ROOT / "katalog/methoden.json").read_text(encoding="utf-8"))
    result = {}
    with closing(catalog.connect(path)) as db, db:
        db.execute("BEGIN")
        for profile in source["methoden"]:
            mid, version = profile["id"], profile["erstfassung"]
            code = f"{mid}/{version}"
            if code not in IMPULSES or profile["impuls"] != IMPULSES[code]:
                continue
            record = catalog.approved(db, mid, version, fictional=fictional)
            if record and record[0] == profile:
                result[code] = record[1]
    return result


def read():
    # Der Systemdienst wählt den Bereich. Der Aufrufer sendet keine Daten.
    with socket.socket(socket.AF_UNIX) as client:
        client.settimeout(6)
        client.connect(SOCKET)
        with client.makefile("rb") as stream:
            raw = stream.readline(1025)
    if len(raw) > 1024 or not raw.endswith(b"\n"):
        raise ValueError
    data = json.loads(raw)
    if not isinstance(data, dict) or any(
        key not in IMPULSES or type(n) is not int or n <= 0 for key, n in data.items()
    ):
        raise ValueError
    return data
