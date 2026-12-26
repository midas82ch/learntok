"""LT-002 · Anmeldung mit fiktiven Daten ohne Modellaufruf über HTTPS oder SSH."""

import http.client
import json
import secrets
import sys

from pilot.__main__ import DOMAIN, TARGET, address, admin, grant


def run():
    if sys.argv[1:] != ["--zugang"]:
        sys.exit("Bewusste Auswahl erforderlich.")
    with address() as base:
        print("Verbindung", base, flush=True)

        def post(path, request, sid="", status=200):
            if base.startswith("https"):
                conn = http.client.HTTPSConnection(DOMAIN, timeout=15)
            else:
                conn = http.client.HTTPConnection(TARGET, timeout=15)
            headers = {"Origin": base, "Content-Type": "application/json"}
            if sid:
                headers["Authorization"] = "Bearer " + sid
            try:
                conn.request("POST", "/api/" + path, json.dumps(request).encode(), headers)
                response = conn.getresponse()
                if response.status != status:
                    sys.exit(f"Unerwarteter HTTP-Status {response.status}")
                return json.loads(response.read())
            finally:
                conn.close()

        post("dialog", {"text": "Hilf mir."}, status=403)
        code = secrets.token_hex(10)
        ids = []
        try:
            nr, link = grant(0)
            ids.append(nr)
            data = {"einladung": link, "code": code, "wiederholung": code}
            for invalid in ("12345", code + "A", "Leer zeichen", "Probe7!"):
                post("zugang", {**data, "code": invalid, "wiederholung": invalid}, status=422)
            post("zugang", {**data, "wiederholung": code[:-1]}, status=422)
            sid = post("zugang", data)["zugang"]
            post("zugang", data, status=410)
            nr, second = grant(0)
            ids.append(nr)
            post("zugang", {**data, "einladung": second}, status=409)
            post("dialog", {"text": "Hilf mir.", "zustimmung": True}, sid, 400)
            post("dialog", {"befehl": "beenden"}, sid)
            post("dialog", {"text": "Ja"}, sid, 403)
            again = post("zugang", {"code": code})
            if again["rest"] != 0 or again["zugang"] == sid:
                sys.exit(1)
            post("dialog", {"befehl": "beenden"}, again["zugang"])
        finally:
            for nr in ids:
                if admin("entfernen", nr) != "OK":
                    sys.exit("Testzugang prüfen.")
        post("zugang", {"code": code}, status=403)
        print("Einladung, Doppeleingabe, Eindeutigkeit, Wiederanmeldung und Löschung geprüft.")


if __name__ == "__main__":
    run()
