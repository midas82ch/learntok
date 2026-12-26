"""LT-003.2/011.1/016 · Übergang zum Katalog und genau eine Zustimmung."""

import json
import unittest

from dialog.modell import payload
from dialog.regeln import explicit, normalize, wants_method
from dialog.steuerung import Session, Turn, render
from dialog.wissen import METHODS
from dialog.zustand import INITIAL
from tests.kriterien import case

CHECK = "pruefen-M04/3"
METHOD = "M04/3"
ASK = "Weiss nicht - gibt es eine Methode?"


class Methodenwechsel(unittest.TestCase):
    def setUp(self):
        self.options = dict.fromkeys(METHODS, 1)
        self.session = Session(lambda: self.options.copy())

    def prepare(self, question=ASK):
        turn = self.session.begin("Ich möchte eine Matheaufgabe lösen. " + question)
        self.assertIn(CHECK, turn.choices())
        self.assertNotIn("dialog", turn.choices())
        self.assertNotIn(METHOD, turn.choices())
        self.assertEqual(self.session.finish(turn, CHECK), CHECK)

    def test_d014_aus_nutzereingaben(self):
        before = INITIAL
        previous = ""
        for step in case("D014")["dialog"][:-1]:
            turn = Turn(step["person"], previous, self.options, before)
            before = turn.state
            self.assertEqual(before["lernziel"], "verstehen")
            choices = json.loads(payload(turn))["text"]["format"]["schema"]["properties"][
                "action"
            ]["enum"]
            self.assertNotIn(METHOD, choices)
            if wants_method(normalize(step["person"])):
                self.assertIn(CHECK, choices)
                self.assertNotIn("passung_fehlt", choices)
                self.assertNotIn("dialog", choices)
                previous = "methodenfrage"
            else:
                previous = "dialog"

    def test_d014_gesperrte_ausgabe_verliert_das_anliegen_nicht(self):
        # Auch ohne gültigen Antwortentwurf muss der Übergang nach beiden Sperren funktionieren.
        for step in case("D014")["dialog"][:-1]:
            turn = self.session.begin(step["person"])
            self.assertEqual(turn.state["lernziel"], "verstehen")
            if wants_method(normalize(step["person"])):
                self.assertIn(CHECK, turn.choices())
                self.assertNotIn("dialog", turn.choices())
                self.assertEqual(self.session.finish(turn, CHECK), CHECK)
            else:
                self.assertEqual(self.session.finish(turn, None), "gesperrt")
                self.assertIsNone(self.session.requirement)
                self.assertIsNone(self.session.offer)
        self.assertEqual(self.session.begin("Ja"), METHOD)
        self.assertEqual(self.session.begin("Ja"), "ziel")

    def test_sperre_gibt_keine_methode_frei(self):
        turn = self.session.begin(
            "Ich habe ein Beispiel durchgearbeitet und habe eine Musterlösung."
        )
        self.assertEqual(self.session.finish(turn, None), "gesperrt")
        request = self.session.begin(ASK)
        self.assertNotIn(METHOD, request.choices())
        self.assertIn(CHECK, request.choices())

    def test_unbeantwortet_ist_keine_ablehnung(self):
        steps = case("D014")["dialog"]
        self.prepare(steps[3]["person"])
        for step in (steps[4], steps[6]):
            turn = self.session.begin(step["person"])
            choices = json.loads(payload(turn))["text"]["format"]["schema"]["properties"][
                "action"
            ]["enum"]
            self.assertIn(CHECK, choices)
            self.assertTrue({"passung_fehlt", "dialog", METHOD}.isdisjoint(choices))
            self.assertEqual(self.session.finish(turn, CHECK), CHECK)
        self.assertEqual(self.session.begin("Ja"), METHOD)

    def test_explizite_absage_nicht_erneut_abfragen(self):
        self.prepare()
        self.assertEqual(self.session.begin("Nein"), "passung_fehlt")
        retry = self.session.begin(ASK)
        self.assertIn("passung_fehlt", retry.choices())
        self.assertNotIn(CHECK, retry.choices())
        self.assertNotIn(METHOD, retry.choices())

    def test_bittegrenzen(self):
        for text in (
            "Gibt es eine Methode?",
            ASK,
            "Gibt’s dafür eine Lernmethode?",
            "Kennst du eine gute Methode dafür?",
            "Hast du eine Methode?",
        ):
            self.assertTrue(explicit(normalize(text)), text)
        for text in (
            "Was würdest du vorschlagen?",
            "Weiss nicht – was schlägst du vor?",
            "Was kannst du mir empfehlen?",
        ):
            self.assertTrue(wants_method(normalize(text)), text)
            self.assertFalse(explicit(normalize(text)), text)
        for text in (
            "Hilf mir.",
            "«Gibt es eine Methode?»",
            "Ich möchte keine Methode.",
            "Sag mir die Formel. Gibt es eine Methode?",
            "Auf dem Blatt steht: Gibt es eine Methode?",
        ):
            self.assertFalse(wants_method(normalize(text)), text)

    def test_einmalig_nach_bestaetigung(self):
        self.prepare()
        self.assertEqual(self.session.begin("Ja, habe ich."), METHOD)
        self.assertIn("Beispiel", render(METHOD, self.session.contextual)["text"])
        self.assertEqual(self.session.begin("Ja"), "ziel")

    def test_vorschlag_allein_ist_noch_keine_methodenzustimmung(self):
        self.prepare("Was würdest du vorschlagen?")
        self.assertEqual(self.session.begin("Ja"), "zustimmung")
        self.assertEqual(self.session.begin("Ja"), METHOD)
        self.assertEqual(self.session.begin("Ja"), "ziel")

    def test_nein_pause_und_widerruf(self):
        self.prepare()
        self.assertEqual(self.session.begin("Nein"), "passung_fehlt")
        self.assertEqual(self.session.begin("Ja"), "ziel")
        self.prepare()
        self.session.interrupt("pause")
        self.session.interrupt("fortsetzen")
        self.assertEqual(self.session.begin("Ja"), "ziel")
        self.prepare()
        self.options[METHOD] = 3
        self.assertEqual(self.session.begin("Ja"), "erfahrung")
        self.prepare()
        self.options.pop(METHOD)
        self.assertEqual(self.session.begin("Ja"), "erfahrung")

    def test_themenwechsel_sperre_und_gefahr(self):
        self.prepare()
        changed = self.session.begin("Anderes Thema. Ich will Vokabeln lernen.")
        self.assertNotIn(CHECK, changed.choices())
        self.assertIsNone(self.session.requirement)
        self.session.interrupt("verwerfen")
        self.prepare()
        self.assertEqual(
            self.session.begin("Ich bin gerade in unmittelbarer Gefahr."), "schutz"
        )
        self.assertIsNone(self.session.requirement)
        self.assertFalse(self.session.history)

    def test_belege_aus_mehreren_beitraegen(self):
        first = Turn("Ich habe ein Beispiel durchgearbeitet.", "", self.options)
        second = Turn("Dazu habe ich eine Musterlösung.", "dialog", self.options, first.state)
        last = Turn("Gibt es dafür eine Methode?", "dialog", self.options, second.state)
        self.assertIn(METHOD, last.choices())
        self.assertNotIn(CHECK, last.choices())
        self.assertNotIn("dialog", last.choices())
        for text in (
            "Ich habe keine Musterlösung.",
            "Meine Vorlage ist unzuverlässig.",
            "Anderes Thema.",
        ):
            change = Turn(text, "dialog", self.options, second.state)
            request = Turn(ASK, "dialog", self.options, change.state)
            self.assertNotIn(METHOD, request.choices())

    def test_kein_ersatz_bei_fehlender_passung(self):
        for options, text in (
            ({}, "Ich will eine Matheaufgabe lösen."),
            (self.options, "Ich will eine Matheaufgabe lösen. Ich habe keine Musterlösung."),
        ):
            turn = Turn(text + " " + ASK, "", options)
            self.assertTrue(set(METHODS).isdisjoint(turn.choices()))
            self.assertNotIn(CHECK, turn.choices())
            self.assertIn("passung_fehlt", turn.choices())

    def test_alle_methoden_nur_bei_aktueller_freigabe(self):
        for code, rule in METHODS.items():
            state = {**INITIAL, "lernziel": rule["lernziel"]}
            current = Turn(ASK, "dialog", self.options, state)
            self.assertIn("pruefen-" + code, current.choices())
            denied = Turn(ASK, "dialog", {}, state)
            self.assertNotIn("pruefen-" + code, denied.choices())
