#!/usr/bin/python3 -I
"""Verdeckte Schlüsseleingabe für die LearnTok-Instanz."""

import getpass
import os
import stat
import sys
import tempfile
import warnings
from pathlib import Path

DIRECTORY = Path("/etc/learntok")
KEY = DIRECTORY / "openai_api_key"


def main() -> None:
    if os.geteuid() != 0 or not sys.stdin.isatty():
        sys.exit("Direkt im SSH-Terminal mit sudo starten.")
    info = DIRECTORY.lstat()
    if (
        not stat.S_ISDIR(info.st_mode)
        or info.st_uid != 0
        or stat.S_IMODE(info.st_mode) != 0o700
    ):
        sys.exit("Verzeichnis muss root gehören und Modus 0700 haben.")
    if KEY.exists() and input("Bisherigen LearnTok-Schlüssel ersetzen? [ja/Nein] ") != "ja":
        sys.exit("Unverändert.")

    warnings.simplefilter("error", getpass.GetPassWarning)
    try:
        key = getpass.getpass("OpenAI-Projektschlüssel (Eingabe unsichtbar): ")
    except (EOFError, KeyboardInterrupt, getpass.GetPassWarning):
        sys.exit("Abgebrochen. Keine Änderung.")
    if not (
        key.startswith("sk-")
        and key.isascii()
        and key.isprintable()
        and " " not in key
        and 20 <= len(key) <= 1024
    ):
        sys.exit("Format nicht plausibel. Keine Änderung.")

    with tempfile.NamedTemporaryFile(dir=DIRECTORY, delete=False) as new:
        temporary = Path(new.name)
        try:
            os.fchmod(new.fileno(), 0o600)
            new.write(key.encode("ascii"))
            new.flush()
            os.fsync(new.fileno())
            os.replace(temporary, KEY)
        finally:
            temporary.unlink(missing_ok=True)
    print(
        "Schlüssel gespeichert. Kein API-Aufruf. Bereits laufende Dienste beim Schlüsselwechsel neu starten."
    )


if __name__ == "__main__":
    main()
