"""LT-002 · Einladungen verwalten. Persönliche Codes bleiben im Browser der Lernenden."""

import http.client
import re
import socket
import subprocess
import sys
import time
import webbrowser
from contextlib import contextmanager
from ipaddress import IPv4Address
from pathlib import Path

from dialog.limit import LIMIT, valid_limit

DOMAIN = "learntok.ma-pi.ch"
PORT = 18276
TARGET = f"127.0.0.1:{PORT}"
ROOT = Path(__file__).resolve().parents[1]


def ssh():
    host = IPv4Address((ROOT / "katalog/exoscale.host").read_text(encoding="utf-8-sig").strip())
    return [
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
        "-i",
        str(Path.home() / ".ssh/learntok_exoscale"),
        f"ubuntu@{host}",
    ]


def admin(*args):
    if not args or not all(
        re.fullmatch(r"[0-9]{1,18}|liste|setzen|entfernen", arg) for arg in args
    ):
        raise ValueError
    command = (
        "sudo -n -u learntok-dialog /usr/bin/python3 -I -B "
        "/usr/local/lib/learntok/dialogdienst/pilot/codezugang.py " + " ".join(args)
    )
    result = subprocess.run([*ssh(), command], capture_output=True, timeout=18, check=True)
    return result.stdout.decode("ascii").strip()


def grant(n):
    if not valid_limit(n):
        raise ValueError
    nr, token = admin(str(n)).split()
    if not nr.isdecimal() or not re.fullmatch(r"[A-Za-z0-9_-]{43}", token):
        raise ValueError
    return nr, token


def ready(public):
    conn = None
    try:
        if public:
            answers = {
                v[4][0] for v in socket.getaddrinfo(DOMAIN, 443, type=socket.SOCK_STREAM)
            }
            if answers != {ssh()[-1].split("@")[1]}:
                return False
            conn = http.client.HTTPSConnection(DOMAIN, timeout=5)
        else:
            conn = http.client.HTTPConnection(TARGET, timeout=3)
        conn.request("GET", "/")
        response = conn.getresponse()
        return response.status == 200 and response.getheader("X-LearnTok") == "pilot"
    except (OSError, http.client.HTTPException):
        return False
    finally:
        if conn:
            conn.close()


@contextmanager
def address(*, local=False):
    if not local and ready(True):
        yield "https://" + DOMAIN
        return
    args = ssh()
    with subprocess.Popen(
        [
            *args[:-1],
            "-o",
            "ExitOnForwardFailure=yes",
            "-N",
            "-L",
            f"{TARGET}:{TARGET}",
            args[-1],
        ],
        stderr=subprocess.DEVNULL,
    ) as proc:
        try:
            for _ in range(60):
                time.sleep(0.2)
                if proc.poll() is not None:
                    break
                if ready(False) and proc.poll() is None:
                    yield "http://" + TARGET
                    return
            raise OSError
        finally:
            if proc.poll() is None:
                proc.terminate()


def main():
    print("LearnTok · Einladungen und Anmeldung")
    print("Bitte zuerst das OpenAI-Budget prüfen. 0 erlaubt nur den Zugangstest.")
    print("Freie Antworten brauchen je zwei Aufrufe mit dem bisherigen Sitzungsverlauf.")
    print(f"Zum Einladen die Anzahl der KI-Aufrufe eingeben (0 bis {LIMIT}).")
    print("L für die Einrichtung auf diesem PC, V für Verwaltung, Eingabetaste zum Anmelden.")
    n = input("Anzahl oder Auswahl: ").strip()
    if n.lower() == "l":
        count = input(f"Wie viele Aufrufe für deinen eigenen Zugang (0 bis {LIMIT})? ").strip()
        if count not in {str(i) for i in range(LIMIT + 1)}:
            print("Bitte eine ganze Zahl von 0 bis 100 eingeben.")
        else:
            with address(local=True) as url:
                nr, token = grant(int(count))
                print(
                    f"Einladung {nr} für diesen PC. Kopiere den ganzen Link in deinen Browser."
                )
                print(url + "/#einladung=" + token)
                print(
                    "Dieses Fenster offen lassen. Dein Code gilt später auch auf https://"
                    + DOMAIN
                    + "/"
                )
                input("Zum Schliessen des SSH-Tunnels die Eingabetaste drücken.")
                return
    elif n.lower() == "v":
        print("Nummer · Status · übrige KI-Aufrufe")
        print(admin("liste") or "Keine Zugänge vorhanden.")
        action = input(
            "Zum Ändern «setzen NUMMER ANZAHL» oder «entfernen NUMMER» eingeben: "
        ).split()
        match action:
            case ["setzen", nr, count] if (
                count in {str(i) for i in range(LIMIT + 1)} and nr.isdecimal()
            ):
                print(admin(*action))
            case ["entfernen", nr] if nr.isdecimal():
                if (
                    input(f"Zugang {nr} endgültig löschen? Zum Bestätigen JA eingeben: ")
                    == "JA"
                ):
                    print(admin(*action))
            case _:
                return
    elif n in {str(i) for i in range(LIMIT + 1)}:
        nr, token = grant(int(n))
        print(f"Einladung {nr} · 24 Stunden gültig · einmal einlösbar")
        print("Kopiere den vollständigen Link und sende ihn privat an eine Person.")
        print("https://" + DOMAIN + "/#einladung=" + token)
        print("Die Person wählt ihren eigenen Code. Später genügt https://" + DOMAIN + "/")
    elif not n:
        with address() as url:
            if url.startswith("http:"):
                print("Der Zugang läuft über SSH. Dieses Fenster bis zum Ende offen lassen.")
            webbrowser.open(url)
            input("Zum Schliessen die Eingabetaste drücken.")
        return
    else:
        print("Bitte eine ganze Zahl von 0 bis 100 eingeben.")
    input("Zum Schliessen die Eingabetaste drücken.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        pass
    except (OSError, subprocess.SubprocessError, ValueError):
        sys.exit(
            "Webzugang nicht verfügbar. Prüfe die SSH-Verbindung und schliesse frühere Zugangsfenster."
        )
