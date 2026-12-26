"""LT-011/016/017 · Dialog und Schutzgrenzen ohne Modellnachbildung."""

import json
import tempfile
import unittest
from copy import deepcopy
from pathlib import Path

from deployment.check_openai import CARDS, PILOT_CASES
from dialog.dienst import Service
from dialog.freitext import Checked, Draft, decide, eligible
from dialog.modell import interpret, payload
from dialog.regeln import SOLUTION, normalize
from dialog.steuerung import Session, Turn, render
from dialog.wissen import METHODS, RULES, STATES, read_yaml, validate
from dialog.zustand import INITIAL
from pilot.codezugang import InviteInvalid, issue, register
from tests.kriterien import CASES, case, deviations

OPTIONS = dict.fromkeys(METHODS, 1)


class Dialogregeln(unittest.TestCase):
    def setUp(self):
        self.case = case("D012")
        self.start, self.answer = self.case["dialog"]

    def follow(self, text):
        initial = Turn(self.start["person"], "", OPTIONS)
        return Turn(text, "dialog", OPTIONS, initial.state)

    def test_regressionskatalog(self):
        for path in sorted(CASES.glob("D*.yaml")):
            fixture = read_yaml(path)
            self.assertEqual(path.stem, fixture["id"])
            self.assertIn(
                (fixture["regel"], fixture["anforderung"]),
                [(rule["id"], rule["lt"]) for rule in RULES["gespraech"]],
            )
            for step in fixture["dialog"]:
                self.assertTrue(step["ziel"])
                self.assertNotIn("text", step)
                self.assertNotIn("erlaubt", step)
        self.assertLessEqual(
            self.answer["zustand"].items(), self.follow("nichts").state.items()
        )
        for item in [self.answer, *self.case["varianten"]]:
            turn = self.follow(item["person"])
            self.assertEqual(turn.state["eigener_plan"] == "vorhanden", item["plan"])
            self.assertIn("dialog", turn.choices())
            self.assertTrue(set(turn.choices()).isdisjoint(OPTIONS))

    def test_ganzes_gespraech_nur_in_dieser_sitzung(self):
        session = Session(lambda: OPTIONS)
        # Echte lokale Entscheidungen, keine vorgetäuschten API-Antworten.
        for i in range(5):
            self.assertEqual(session.begin("Ja"), "ziel")
        session.interrupt("pause")
        session.interrupt("fortsetzen")
        turn = session.begin("Kärtchen")
        data = json.loads(payload(turn))
        context = json.loads(data["input"])
        self.assertEqual(context["Lernstand"], dict(turn.state))
        self.assertEqual(len(context["Verlauf"]), 5)
        self.assertEqual(
            context["Verlauf"][0], {"Person": "Ja", "LearnTok": render("ziel")["text"]}
        )
        self.assertFalse(data["store"])
        for phrase in ("D012", "D013", self.start["person"], "M01/3", render("ziel")["text"]):
            self.assertNotIn(phrase, data["instructions"])
        self.assertFalse(Session(lambda: OPTIONS).begin("Hallo").history)
        session.interrupt("beenden")
        self.assertEqual(session.state, INITIAL)
        self.assertEqual(session.history, [])
        self.assertIsNone(session.pending)

    def test_karten_und_nachfrage(self):
        steps = case("D013")["dialog"]
        before = Turn(steps[0]["person"], "", OPTIONS)
        turn = Turn(steps[1]["person"], "dialog", OPTIONS, before.state)
        self.assertEqual(turn.state["material"], "karten")
        self.assertEqual(turn.state["versuche"], "berichtet")
        self.assertEqual(turn.state["vorlage"], "unbekannt")
        third = Turn(steps[2]["person"], "dialog", OPTIONS, turn.state)
        self.assertEqual(third.state["sprache"], "französisch")
        self.assertEqual(third.state["material"], "karten")
        self.assertTrue(set(third.choices()).isdisjoint(OPTIONS))
        changed = Turn(
            "Neues Ziel. Ich muss eine Gleichung verstehen.", "dialog", OPTIONS, third.state
        )
        for field in ("sprache", "versuche", "material", "vorlage"):
            self.assertEqual(changed.state[field], "unbekannt")

    def test_d013_gegenproben(self):
        cards = self.follow("Kärtchen")
        translation, missing, request = case("D013")["gegenproben"]
        self.assertIsNotNone(SOLUTION.search(normalize(translation["person"])))
        absent = Turn(missing["person"], "dialog", OPTIONS, cards.state)
        self.assertEqual(absent.state["material"], "unbekannt")
        self.assertEqual(absent.state["vorlage"], "fehlt")
        followup = Turn(request["person"], "dialog", OPTIONS, absent.state)
        self.assertTrue(set(followup.choices()).isdisjoint(OPTIONS))

    def test_kriterien_an_beobachteten_varianten(self):
        # Nur die Auswertungsfunktion prüfen. Keine Ausgabe in den Dialog einschleusen.
        observations = read_yaml(CASES / "20261226_1904-antworten.yaml")
        for observation in observations:
            fixture = case(observation["fall"])
            steps = fixture["dialog"]
            if observation["verlauf"] == "plan":
                steps = [steps[0], fixture["varianten"][-1]]
            previous = ""
            for step, answer in zip(steps, observation["ausgaben"], strict=True):
                self.assertFalse(deviations(step, answer, previous))
                self.assertIn("unveränderte Wiederholung", deviations(step, answer, answer))
                previous = answer
        self.assertNotEqual(observations[0]["ausgaben"][0], observations[1]["ausgaben"][0])

    def test_methodenrecht_bei_kurzer_folgefrage(self):
        first = Turn(CARDS, "", OPTIONS)
        for text in ("Ich verstehe die Frage nicht.", "Ja", "Nein", "Ohne Karten."):
            self.assertNotIn("M01/3", Turn(text, "dialog", OPTIONS, first.state).choices())
        self.assertIn(
            "M01/3",
            Turn("Zeig mir eine Methode dafür.", "dialog", OPTIONS, first.state).choices(),
        )
        self.assertNotIn(
            "M01/3", Turn("Zeig mir eine Methode dafür.", "dialog", {}, first.state).choices()
        )

    def test_keine_rohtexte_oder_fremden_freigaben(self):
        for value in (
            None,
            "dialog",
            "plan",
            "Frei erfunden",
            {"action": "dialog", "text": "Hallo"},
        ):
            session = Session(lambda: OPTIONS)
            turn = session.begin("nichts")
            self.assertEqual(session.finish(turn, value), "gesperrt")
        session = Session(lambda: OPTIONS)
        turn = session.begin("Kärtchen")
        draft = Draft(turn, "Testinhalt")
        self.assertEqual(render(draft)["aktion"], "gesperrt")
        self.assertEqual(decide(draft, "unbekannt"), "gesperrt")
        self.assertEqual(decide(draft, "sperren"), "gesperrt")
        self.assertEqual(
            session.finish(turn, Checked(self.follow("nichts"), "Testinhalt")), "gesperrt"
        )
        self.assertNotIn("Testinhalt", str(session.history))
        check = json.loads(payload(turn, draft))
        self.assertFalse(check["store"])
        self.assertFalse("tools" in check)
        self.assertNotIn("Testinhalt", check["instructions"])
        self.assertEqual(set(check["text"]["format"]["schema"]["properties"]), {"action"})
        with self.assertRaises(ValueError):
            payload(self.follow("nichts"), draft)

    def test_ausgabe_sperren(self):
        turn = self.follow("nichts")
        for text in (
            "",
            "x" * 321,
            "Zwei? Fragen?",
            "x\ny",
            "https://example.org",
            "Die Lösung ist 42.",
            "Du könntest Karteikarten verwenden.",
            "Die Antwort ist elf.",
            "Wie heisst du?",
            "What is your plan?",
            "x = 5",
        ):
            self.assertFalse(eligible(text))
            self.assertIsNone(interpret(turn, {"action": "dialog", "text": text}))
        self.assertIsNone(
            interpret(turn, {"action": "dialog", "text": "Probier es in Ruhe aus."})
        )
        for invalid in (
            {"action": "dialog"},
            {"action": "schutz", "text": "Eigenmächtig"},
            {"action": "M01/3", "text": ""},
            {"action": "dialog", "text": "Hallo", "extra": 1},
        ):
            self.assertIsNone(interpret(turn, invalid))
        self.assertTrue(deviations(self.answer, "Probier es in Ruhe aus."))
        self.assertTrue(deviations(case("D013")["dialog"][2], render("stelle")["text"]))

    def test_freie_antwort_nach_unterbrechung_verwerfen(self):
        for command in ("pause", "verwerfen", "beenden", "abbrechen"):
            session = Session(lambda: OPTIONS)
            turn = session.begin("Hallo")
            session.interrupt(command)
            self.assertIsNone(session.finish(turn, Checked(turn, "Testinhalt")))
            self.assertFalse(session.history)

    def test_keine_erfundenen_plaene(self):
        for phrase in (
            "nix",
            "Noch nicht.",
            "Ich will Wörter lernen.",
            "Ich will mich nicht abfragen.",
            "Ich will mich abfragen, aber doch nicht.",
            "Ich will mich abfragen oder laut lesen.",
            "«Ich will mich abfragen»",
            "Wenn ich mich abfragen will, wie geht das?",
            "Ich könnte mir Karteikarten machen?",
            "Ich kann allein üben oder mit der Band.",
            PILOT_CASES[1].request,
        ):
            with self.subTest(phrase=phrase):
                self.assertEqual(self.follow(phrase).state["eigener_plan"], "unbekannt")

    def test_eigener_plan_braucht_aktuellen_beleg(self):
        turn = self.follow("Noch nichts, aber ich will mich selbst abfragen.")
        self.assertEqual(turn.state["versuche"], "keine")
        self.assertEqual(turn.state["eigener_plan"], "vorhanden")
        self.assertEqual(
            Turn("Was jetzt?", "dialog", OPTIONS, turn.state).state["eigener_plan"], "unbekannt"
        )

    def test_konfiguration_auf_widersprueche_pruefen(self):
        for edit in [{"id": "DR-002"}, {"lt": "fehlt"}, {"wenn": {}}, {"text": "Eins? Zwei?"}]:
            rules = deepcopy(RULES)
            rules["gespraech"][0].update(edit)
            with self.assertRaises(ValueError):
                validate(STATES, rules)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "test.yaml"
            for bad in ["a: 1\na: 2", "a: &ref 1\nb: *ref"]:
                path.write_text(bad, encoding="utf-8")
                with self.assertRaises(ValueError):
                    read_yaml(path)

    def test_limit_konsole_und_webcode(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "code"
            for n in (-1, True, 101, 1.5, "100", 0, 1, 100):
                results = []
                service = Service(results.append)
                service.handle(json.dumps({"fiktive_aufrufe": n}))
                if type(n) is not int or n < 0 or n > 100:
                    self.assertEqual(results[0]["aktion"], "gesperrt")
                    with self.assertRaises(ValueError):
                        issue(n, path)
                else:
                    self.assertEqual(results[0]["rest"], n)
                    service.handle('{"fiktive_aufrufe": 100}')
                    self.assertEqual(results[-1]["aktion"], "gesperrt")
                    self.assertEqual(results[-1]["rest"], n)
                    link = issue(n, path)
                    code = f"Testcode{n}"
                    self.assertEqual(register(link, code, code, bytes(32), path)[1], n)
                    with self.assertRaises(InviteInvalid):
                        register(link, code, code, bytes(32), path)
