"""Einstieg für die beiden isolierten Systemkonten, mit python3 -I -B gestartet."""

import json
import sqlite3
import sys
from pathlib import Path


def main():
    # Nur das vom Administrator installierte, schreibgeschützte Paket laden.
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    if sys.argv[1:] == ["lesen"]:
        from dialog.freigaben import snapshot
        from katalog.catalog import DATABASE

        print(json.dumps(snapshot(DATABASE, fictional=True)), flush=True)
    elif sys.argv[1:] == ["fiktiv"]:
        from dialog.dienst import main as serve

        serve()
    else:
        sys.exit(2)


if __name__ == "__main__":
    try:
        main()
    except (OSError, sqlite3.Error, ValueError, TypeError, KeyError, RuntimeError, ImportError):
        sys.exit(1)
