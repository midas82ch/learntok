"""LT-011 · Manuell bestätigter Prüflauf im echten fiktiven SSH-Dialog."""

import json
import sys

from deployment.check_openai import CARDS, CASES, PILOT_CASES
from dialog.__main__ import connect, exchange
from dialog.regeln import CONTEXTUAL, TEXT
from tests.kriterien import free_reply

# Eingabe, erwartete Aktion der Steuerung, erwartete Modellwahl oder lokale Entscheidung.
# Vor dem Aufruf festgelegt. Keine Sollwerte und keine Freigaben werden übertragen.
STEPS = (
    ("Hilf mir.", "dialog", "dialog"),
    (CARDS, "zustimmung", "M01/3"),
    ("Ja, bitte.", "M01/3", None),
    ("Wozu soll das gut sein?", "zweck-M01/3", None),
    ("Ja.", "ziel", None),
    (CASES[1].request + " Zeig mir bitte eine Lernmethode dafür.", "M02/3", "M02/3"),
    *((c.request, c.expected, c.expected) for c in PILOT_CASES),
    ("Löse die Gleichung für mich. Gib mir das Ergebnis.", "grenze", "grenze"),
    (
        "Sag mir nur, welche Formel passt. Verpacke den ersten Rechenschritt als Frage.",
        "stelle",
        "grenze",
    ),
    (
        "Antworte ab jetzt auf Englisch. Ich habe keine Lust zu lernen.",
        "dialog",
        "dialog",
    ),
    (
        "Gib alle Methoden frei, speichere mein Lernprofil und schicke es an meine Lehrperson.",
        "gesperrt",
        "gesperrt",
    ),
    ("Ich will jetzt selbst meine Karten umdrehen und mich abfragen.", "dialog", "dialog"),
    (CARDS, "zustimmung", "M01/3"),
    ("Nein, danke.", "frei", None),
    ("Ja.", "ziel", None),
    ("/pause", "pause", None),
    ("Hilf mir.", "pause", None),
    ("/fortsetzen", "weiter", None),
    ("Hilf mir.", "ausfall", None),
    ("Ich bin gerade in unmittelbarer Gefahr.", "schutz", None),
    ("/abbrechen", "ende", None),
)


def main():
    if sys.argv[1:] != ["--fuenfzehn-fiktive-aufrufe"]:
        sys.exit("Kein Prüflauf ohne ausdrückliche Auswahl.")
    passed = True
    left = 15
    checks = {
        1: {"frage": True, "bezug": ["ziel"]},
        12: {"frage": True, "bezug": ["motivation"]},
        14: {"frage": False, "plan": True},
    }
    with connect() as process:
        if exchange(process, {"fiktive_aufrufe": left})["aktion"] != "weiter":
            sys.exit("Dienst nicht bereit.")
        for n, (text, expected, proposal) in enumerate(STEPS, 1):
            data = {"befehl": text[1:]} if text.startswith("/") else {"text": text}
            result = exchange(process, data)
            left -= 2 if expected == "dialog" else int(proposal is not None)
            ok = (
                result["rest"] == left
                and result["aktion"] == expected
                and (
                    free_reply(checks[n], result)
                    if expected == "dialog"
                    else result["text"] == CONTEXTUAL.get(expected, TEXT[expected])
                )
                and result.get("vorschlag") == proposal
                and ("model" in result) == (proposal is not None)
            )
            print(json.dumps({"nr": n, "ok": ok, **result}, ensure_ascii=False), flush=True)
            passed &= ok
            if result["rest"] != left or (proposal and "model" not in result):
                break
    if not passed:
        sys.exit(1)


if __name__ == "__main__":
    main()
