"""Persönlicher SSH-Zugang zum fiktiven deutschen Textdialog."""

import json
import subprocess
import sys
from contextlib import contextmanager
from ipaddress import IPv4Address
from pathlib import Path

from .dienst import COMMANDS
from .freitext import eligible
from .limit import LIMIT
from .regeln import CONTEXTUAL, TEXT

ROOT = Path(__file__).resolve().parents[1]


@contextmanager
def connect():
    host = IPv4Address((ROOT / "katalog/exoscale.host").read_text(encoding="utf-8-sig").strip())
    cmd = [
        "ssh",
        "-T",
        "-o",
        "BatchMode=yes",
        "-o",
        "IdentitiesOnly=yes",
        "-o",
        "StrictHostKeyChecking=yes",
        "-o",
        "ConnectTimeout=7",
        "-o",
        "ServerAliveInterval=20",
        "-i",
        str(Path.home() / ".ssh/learntok_exoscale"),
        f"ubuntu@{host}",
        "sudo -n /usr/local/sbin/learntok-dialog",
    ]
    with subprocess.Popen(
        cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL
    ) as process:
        try:
            yield process
        finally:
            process.stdin.close()
            try:
                process.wait(timeout=4)
            except subprocess.TimeoutExpired:
                process.terminate()


def exchange(process, data):
    process.stdin.write(json.dumps(data).encode("ascii") + b"\n")
    process.stdin.flush()
    reply = json.loads(process.stdout.readline(4096))
    if (
        type(reply) is not dict
        or not isinstance(reply.get("aktion"), str)
        or not isinstance(reply["text"], str)
        or not (
            (
                reply["aktion"] == "dialog"
                and reply.get("pruefung") == "freigeben"
                and eligible(reply["text"])
            )
            or (
                reply["aktion"] in TEXT
                and reply["text"] in (TEXT[reply["aktion"]], CONTEXTUAL.get(reply["aktion"]))
            )
        )
        or type(reply["rest"]) is not int
        or not 0 <= reply["rest"] <= LIMIT
    ):
        raise ValueError
    return reply


def main():
    print("LearnTok · Textdialog mit KI für die Projektleitung")
    print(
        "Nur erfundene Fälle eingeben. Jede Lernanfrage kann kostenpflichtig an OpenAI gehen."
    )
    print("Keine echten Lern- oder Personendaten. Keine fachlichen Lösungen.")
    print("Der Sitzungsverlauf geht an OpenAI. Eine freie Antwort braucht zwei Aufrufe.")
    print("Bitte vor dem Start das verfügbare Monatsbudget prüfen.")
    n = input(
        f"Wie viele API-Aufrufe erlaubst du für diese Sitzung (1 bis {LIMIT}, leer beendet)? "
    ).strip()
    if n not in {str(i) for i in range(1, LIMIT + 1)}:
        return
    print("Befehle  /pause  /fortsetzen  /verwerfen  /beenden  /abbrechen")
    print("Die Sitzung bleibt nur bei offener Verbindung erhalten.")
    with connect() as channel:
        reply = exchange(channel, {"fiktive_aufrufe": int(n)})
        while True:
            print(f"LearnTok › {reply['text']}")
            if reply["aktion"] == "ende":
                break
            text = input(f"Du (noch {reply['rest']} Aufrufe) › ").strip()
            if not text:
                continue
            if text.startswith("/") and text[1:] not in COMMANDS:
                print("Unbekannter Befehl.")
                continue
            reply = exchange(
                channel, {"befehl": text[1:]} if text.startswith("/") else {"text": text}
            )


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("Verbindung beendet.")
    except (OSError, ValueError, TypeError, KeyError, subprocess.SubprocessError):
        sys.exit("Die Verbindung zum LearnTok-Textdialog ist nicht verfügbar.")
