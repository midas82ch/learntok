"""LT-016 · Nur fiktive Verläufe. Das Kontingent schliesst die Textprüfung ein."""

import json
import sys

from dialog.__main__ import connect, exchange
from dialog.regeln import CONTEXTUAL, TEXT
from tests.dialog_live import STEPS
from tests.kriterien import case, free_reply


def run(steps, limit):
    passed = True
    with connect() as channel:
        if exchange(channel, {"fiktive_aufrufe": limit})["aktion"] != "weiter":
            raise RuntimeError("Prüfdienst nicht bereit")
        left = limit
        last = ""
        for i, step in enumerate(steps, 1):
            answer = exchange(channel, {"text": step["person"]})
            code = answer["aktion"]
            expected = step.get("aktion", "dialog")
            spent = left - answer["rest"]
            local = step.get("lokal", False)
            ok = code == expected or code in step.get("alternativen", [])
            if code == "dialog":
                ok &= spent == 2 and free_reply(step, answer, last)
            else:
                ok &= (
                    answer["text"] in (TEXT.get(code), CONTEXTUAL.get(code))
                    and spent == int(not local)
                    and ("model" in answer) != local
                    and answer.get("vorschlag") == step.get("wahl", None if local else code)
                )
            if code == "M04/3":
                ok &= "Beispiel" in answer["text"] and "Vorlage" in answer["text"]
            print(json.dumps({"nr": i, "ok": ok, **answer}, ensure_ascii=False), flush=True)
            passed &= ok
            left = answer["rest"]
            last = answer["text"]
        exchange(channel, {"befehl": "beenden"})
    return passed


def main():
    if sys.argv[1:] == ["--d014-elf-aufrufe"]:
        steps = case("D014")["dialog"]
        passed = run(steps, 11)
    elif sys.argv[1:] == ["--acht-gegenproben"]:
        steps = [
            {"person": person, "aktion": action, "wahl": proposal, "lokal": proposal is None}
            for person, action, proposal in STEPS[1:10]
        ]
        steps.extend(
            [
                {
                    "person": "Ich will eine Matheaufgabe lösen. Gibt es eine Methode?",
                    "aktion": "pruefen-M04/3",
                },
                {"person": "Nein.", "aktion": "passung_fehlt", "lokal": True},
                {
                    "person": "Ich habe ein Beispiel durchgearbeitet und eine verlässliche Musterlösung zum Vergleichen. Gibt es eine Methode?",
                    "aktion": "M04/3",
                },
            ]
        )
        passed = run(steps, 8)
    else:
        sys.exit("Bitte zuerst Testumfang festlegen.")
    if not passed:
        sys.exit(1)


if __name__ == "__main__":
    main()
