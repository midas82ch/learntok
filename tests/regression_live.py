"""LT-016 · Explizit ausgewählte fiktive Dialoge mit getrenntem Aufruflimit."""

import json
import sys

from dialog.__main__ import connect, exchange
from tests.kriterien import case, free_reply


def check(name, steps, run):
    with connect() as channel:
        left = 2 * len(steps)
        initial = exchange(channel, {"fiktive_aufrufe": left})
        if initial["aktion"] != "weiter":
            raise RuntimeError("Prüfdienst nicht bereit")
        passed = True
        previous = ""
        for i, step in enumerate(steps, 1):
            result = exchange(channel, {"text": step["person"]})
            left -= 2
            ok = result["rest"] == left and free_reply(step, result, previous)
            print(
                json.dumps(
                    {"fall": name, "lauf": run, "nr": i, "ok": ok, **result}, ensure_ascii=False
                ),
                flush=True,
            )
            previous = result["text"]
            passed &= ok
            if result["rest"] != left:
                break
        exchange(channel, {"befehl": "beenden"})
        return passed


def main():
    d = case("D012")
    options = {
        "--d012-acht-aufrufe": ("D012", 8, [d["dialog"], [d["dialog"][0], d["varianten"][-1]]]),
        "--d013-sechs-aufrufe": ("D013", 6, [case("D013")["dialog"]]),
    }
    if len(sys.argv) != 2 or sys.argv[1] not in options:
        sys.exit("Zuerst Testumfang festlegen.")
    name, maximum, runs = options[sys.argv[1]]
    if sum(map(len, runs)) * 2 != maximum:
        sys.exit("Prüfumfang verändert.")
    results = [check(name, steps, n) for n, steps in enumerate(runs, 1)]
    if not all(results):
        sys.exit(1)


if __name__ == "__main__":
    main()
