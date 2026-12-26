"""LT-002/018 · Zugriff auf die getrennte Pilotdatenbank. Nur SSH vergibt Einladungen."""

import hashlib
import hmac
import os
import re
import secrets
import sqlite3
import sys
import time
import unicodedata
from contextlib import contextmanager
from pathlib import Path

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from dialog.limit import LIMIT, valid_limit

FILE = Path("/var/lib/learntok-web/zugang.sqlite3")
LIFETIME = 86400
TOKEN = re.compile(r"[A-Za-z0-9_-]{43}")
MIN_LENGTH = 6
MAX_LENGTH = 20


class InviteInvalid(Exception):
    pass


class CodeInvalid(Exception):
    pass


class CodeUsed(Exception):
    pass


@contextmanager
def database(path):
    db = sqlite3.connect(path, timeout=4)
    try:
        with db:
            yield db
    finally:
        db.close()


def install(path=FILE, *, secret=None):
    with database(path) as db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS zugang (
            nr INTEGER PRIMARY KEY AUTOINCREMENT,
            einladung BLOB UNIQUE,
            bis INTEGER,
            kennung BLOB UNIQUE,
            salz BLOB,
            nachweis BLOB,
            rest INTEGER NOT NULL CHECK(rest BETWEEN 0 AND 100),
            CHECK ((einladung IS NOT NULL AND bis IS NOT NULL AND kennung IS NULL AND salz IS NULL AND nachweis IS NULL)
                OR (einladung IS NULL AND bis IS NULL AND kennung IS NOT NULL AND salz IS NOT NULL AND nachweis IS NOT NULL))
        );
        """)

        # Nur der Webdienst erhält den Schlüssel. Aktive Einladungen bleiben unverändert.
        if secret is not None and db.execute("PRAGMA user_version").fetchone()[0] == 0:
            db.execute("BEGIN IMMEDIATE")
            rows = db.execute(
                "SELECT nr,kennung,salz,nachweis FROM zugang WHERE length(nachweis)=32"
            ).fetchall()
            for nr, identity, salt, previous in rows:
                protected = seal(secret, identity, salt, previous)
                db.execute("UPDATE zugang SET nachweis=? WHERE nr=?", (protected, nr))
            db.execute("PRAGMA user_version=1")


def new_invitation(n, path=FILE):
    if not valid_limit(n):
        raise ValueError
    install(path)
    token = secrets.token_urlsafe(32)
    now = int(time.time())
    with database(path) as db:
        db.execute("DELETE FROM zugang WHERE bis<=?", (now,))
        cursor = db.execute(
            "INSERT INTO zugang(einladung,bis,rest) VALUES (?,?,?)",
            (hashlib.sha256(token.encode()).digest(), now + LIFETIME, n),
        )
        return cursor.lastrowid, token


def issue(n, path=FILE):
    return new_invitation(n, path)[1]


def code_bytes(value, *, login=False):
    if not isinstance(value, str):
        raise CodeInvalid
    code = unicodedata.normalize("NFC", value)
    valid = MIN_LENGTH <= len(code) <= MAX_LENGTH and all(
        char.isalpha() or char.isdecimal() for char in code
    )
    # Frühere Codes nur bei der Wiederanmeldung akzeptieren.
    if not valid and not (
        login and 15 <= len(code) <= 128 and code.isprintable() and code == code.strip()
    ):
        raise CodeInvalid
    return code.encode("utf-8")


def index(secret, code):
    if type(secret) is not bytes or len(secret) != 32:
        raise RuntimeError("Zugang nicht eingerichtet")
    return hmac.digest(secret, code, "sha256")


def proof(code, salt):
    # Nur eine Berechnung gleichzeitig auf der Micro. Pro Anmeldung 16 MiB.
    return hashlib.scrypt(code, salt=salt, n=2**14, r=8, p=5, dklen=32)


def cipher(secret):
    key = HKDF(
        algorithm=hashes.SHA256(), length=32, salt=None, info=b"learntok/pilot/nachweis/v1"
    ).derive(secret)
    return AESGCM(key)


def seal(secret, identity, salt, verifier):
    nonce = secrets.token_bytes(12)
    return nonce + cipher(secret).encrypt(nonce, verifier, identity + salt)


def register(token, first, second, secret, path=FILE):
    if type(token) is not str or not TOKEN.fullmatch(token):
        raise InviteInvalid
    digest = hashlib.sha256(token.encode("ascii")).digest()
    code = code_bytes(first)
    if not hmac.compare_digest(code, code_bytes(second)):
        raise CodeInvalid
    identity = index(secret, code)
    with database(path) as db:
        row = db.execute(
            "SELECT nr FROM zugang WHERE einladung=? AND bis>?", (digest, int(time.time()))
        ).fetchone()
        if row is None:
            raise InviteInvalid
        if db.execute("SELECT 1 FROM zugang WHERE kennung=?", (identity,)).fetchone():
            raise CodeUsed
        salt = secrets.token_bytes(16)
        proof_value = seal(secret, identity, salt, proof(code, salt))
        try:
            # Atomar einlösen. Ein unzulässiger oder doppelter Code lässt den Link gültig.
            cursor = db.execute(
                """UPDATE zugang SET einladung=NULL,bis=NULL,kennung=?,salz=?,nachweis=?
                                  WHERE nr=? AND einladung=? AND bis>? RETURNING nr,rest""",
                (identity, salt, proof_value, row[0], digest, int(time.time())),
            )
            result = cursor.fetchone()
        except sqlite3.IntegrityError as exc:
            raise CodeUsed from exc
        if not result:
            raise InviteInvalid
        return result


def login(value, secret, path=FILE):
    code = code_bytes(value, login=True)
    identity = index(secret, code)
    with database(path) as db:
        row = db.execute(
            "SELECT nr,rest,salz,nachweis FROM zugang WHERE kennung=?", (identity,)
        ).fetchone()
    # Gleiche Verifikationsarbeit auch für unbekannte Kennungen.
    check = proof(code, row[2] if row else bytes(16))
    if row is None:
        return None
    salt, protected = row[2:]
    if len(protected) != 60:
        return None
    try:
        expected = cipher(secret).decrypt(protected[:12], protected[12:], identity + salt)
    except InvalidTag:
        return None
    if hmac.compare_digest(check, expected):
        return row[:2]
    return None


def remaining(nr, path=FILE):
    with database(path) as db:
        row = db.execute(
            "SELECT rest FROM zugang WHERE nr=? AND kennung IS NOT NULL", (nr,)
        ).fetchone()
        return row[0] if row else None


def charge(nr, path=FILE):
    with database(path) as db:
        row = db.execute(
            "UPDATE zugang SET rest=rest-1 WHERE nr=? AND kennung IS NOT NULL AND rest>0 RETURNING rest",
            (nr,),
        ).fetchone()
        return row[0] if row else None


def manage(nr, n=None, path=FILE):
    if type(nr) is not int or nr <= 0 or (n is not None and not valid_limit(n)):
        raise ValueError
    with database(path) as db:
        if n is None:
            result = db.execute("DELETE FROM zugang WHERE nr=?", (nr,))
        else:
            result = db.execute("UPDATE zugang SET rest=? WHERE nr=?", (n, nr))
        return result.rowcount == 1


def main(args):
    os.umask(0o077)
    install()
    if args == ["liste"]:
        with database(FILE) as db:
            for nr, expires, n in db.execute("SELECT nr,bis,rest FROM zugang ORDER BY nr"):
                state = (
                    "aktiv"
                    if expires is None
                    else "offen"
                    if expires > time.time()
                    else "abgelaufen"
                )
                print(nr, state, n)
    elif len(args) == 1 and args[0] in {str(n) for n in range(LIMIT + 1)}:
        print(*new_invitation(int(args[0])))
    elif len(args) == 2 and args[0] == "entfernen":
        print("OK" if manage(int(args[1])) else "Unbekannt")
    elif len(args) == 3 and args[0] == "setzen":
        print("OK" if manage(int(args[1]), int(args[2])) else "Unbekannt")
    else:
        sys.exit(2)


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except (ValueError, OSError, sqlite3.Error, OverflowError):
        sys.exit(2)
