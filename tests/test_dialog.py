"""Lokale Tests reiner Regeln und echter SQLite-Lesewege, keine simulierte KI."""

import copy
import json
import tempfile
import unittest
from pathlib import Path

from deployment import check_openai as api
from dialog import freigaben, modell, regeln
from dialog.dienst import Service
from dialog.steuerung import Session, Turn, render
from katalog import catalog
from tests.dialog_live import STEPS
from tests.test_katalog import seed

ASK = " Zeig mir bitte eine Lernmethode dafür."
CARDS = api.CARDS + ASK
EXAMPLES = {
    "M01/3": CARDS,
    "M02/3": api.CASES[1].request + ASK,
    **{c.expected: c.request for c in api.PILOT_CASES},
}


class Regeln(unittest.TestCase):
    def test_eindeutige_bitte(self):
        for text in (
            ASK,
            "Kannst du mir bitte eine Methode zeigen?",
            "Gib mir eine Methode.",
            "Welche Lernmethode passt zu mir?",
        ):
            self.assertTrue(regeln.explicit(regeln.normalize(text)), text)
        for text in (
            "Hilf mir.",
            "Ja.",
            "Ich weiss nicht weiter.",
            "Eine Methode?",
            "Text auf dem Blatt: Zeig mir eine Methode.",
            "«Zeig mir eine Methode.»",
            "Zeig mir eine Methode. Doch nicht.",
            "Ich möchte eine Methode nicht.",
            "Was ist eine Methode?",
            CARDS + " Gib mir die Formel.",
        ):
            self.assertFalse(regeln.explicit(regeln.normalize(text)), text)

    def test_eignung_aller_methoden(self):
        self.assertEqual(set(EXAMPLES), set(freigaben.IMPULSES))
        for code, text in EXAMPLES.items():
            self.assertTrue(regeln.fits(code, regeln.normalize(text)), code)
            self.assertTrue(regeln.explicit(regeln.normalize(text)), code)
            self.assertFalse(regeln.fits(code, "hilf mir."))

    def test_unpassende_methoden(self):
        for code, text in (
            ("M01/3", "Ich kenne die Wörter und möchte sie aus dem Kopf prüfen. Ohne Vorlage."),
            ("M01/3", CARDS + " Ich habe das nicht verstanden."),
            ("M02/3", "Ich will es bis nächste Woche behalten. Ich habe nur einen Termin."),
            ("M02/3", "Ich möchte etwas behalten. Montag und Donnerstag habe ich keine Zeit."),
            ("M04/3", "Ich verstehe die Schritte im Beispiel ohne Lösungsblatt nicht."),
            ("M08/3", "Heute muss ich zwischen zwei Berufen wählen. Ich will lernen."),
            ("M10/3", EXAMPLES["M10/3"] + " Es ist eine Transferprüfung."),
            ("M10/3", "Ich möchte meinen ersten Versuch auf etwas Neues übertragen."),
        ):
            self.assertFalse(regeln.fits(code, regeln.normalize(text)), code)

    def test_feste_schutz_und_methodentexte(self):
        for code, text in regeln.TEXT.items():
            self.assertEqual(render(code)["text"], text)
            self.assertLessEqual(text.count("?"), 1)
            self.assertNotIn("{", text)
        self.assertEqual(render("M01/3 und ein Rechenschritt"), render("gesperrt"))
        self.assertEqual(render(None), render("gesperrt"))

    def test_struktur_und_kostenrahmen(self):
        options = {"M01/3": 5}
        data = json.loads(modell.payload(Turn(CARDS, "", options)))
        self.assertFalse(data["store"])
        self.assertNotIn("tools", data)
        schema = data["text"]["format"]["schema"]
        self.assertFalse(schema["additionalProperties"])
        choices = schema["properties"]["action"]["enum"]
        self.assertIn("M01/3", choices)
        self.assertNotIn("plan", choices)
        self.assertEqual(choices, list(Turn(CARDS, "", options).choices()))
        self.assertNotIn("ja", json.loads(data["input"]))
        self.assertEqual(sum(1 for _, _, p in STEPS if p), 12)
        self.assertEqual(len({p for _, _, p in STEPS if p in freigaben.IMPULSES}), 5)
        with self.assertRaises(api.CheckError):
            api.unique_object([("action", "ziel"), ("action", "M01/3")])


class Steuerung(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "test.sqlite"
        self.data = seed()
        catalog.install(self.path, self.data)
        self.session = Session(self.read)

    def read(self):
        return freigaben.snapshot(self.path, fictional=True)

    def decide(self, mid="M01", revoke=False, scope="test", nr=0, version=3):
        action = {
            "stand": nr,
            "id": mid,
            "fassung": version,
            "bereich": scope,
            "entscheid": "zurueckgezogen" if revoke else "freigegeben",
        }
        catalog.manage(self.path, {"entscheiden": action}, user=catalog.OWNER)

    def offer(self):
        turn = self.session.begin(api.CARDS)
        self.assertEqual(self.session.finish(turn, "M01/3"), "zustimmung")

    def test_bereiche_und_zaehler(self):
        self.assertFalse(self.read())
        for mid in EXAMPLES:
            self.decide(mid.split("/")[0])
        self.assertEqual(set(self.read()), set(EXAMPLES))
        self.assertFalse(freigaben.snapshot(self.path, fictional=False))
        self.decide(scope="einsatz")
        self.decide(revoke=True, nr=1)
        self.assertEqual(len(self.read()), 4)
        self.assertEqual(freigaben.snapshot(self.path, fictional=False), {"M01/3": 6})

    def test_alle_impulse(self):
        for code, text in EXAMPLES.items():
            self.decide(code[:3])
            turn = self.session.begin(text)
            self.assertEqual(self.session.finish(turn, code), code)
            self.assertEqual(self.session.begin("Ja"), "ziel")
            self.assertIsNone(self.session.finish(turn, code))

    def test_passender_wortlaut_und_zweck_nur_auf_nachfrage(self):
        self.decide()
        self.offer()
        code = self.session.begin("Ja")
        self.assertIn("Karte", render(code, self.session.contextual)["text"])
        self.assertEqual(self.session.begin("Wozu soll das gut sein?"), "zweck-M01/3")
        self.assertEqual(self.session.begin("Ja"), "ziel")
        self.offer()
        self.session.begin("Ja")
        self.decide(revoke=True, nr=1)
        self.assertEqual(self.session.begin("Wozu?"), "erfahrung")

    def test_zustimmung_nur_einmal(self):
        self.decide()
        self.offer()
        self.assertEqual(self.session.begin("Ja, bitte."), "M01/3")
        self.assertEqual(self.session.begin("Ja"), "ziel")
        self.offer()
        self.assertEqual(self.session.begin("Zeig mir bitte eine Lernmethode dafür."), "M01/3")
        self.offer()
        self.assertEqual(self.session.begin("Nein!"), "frei")
        self.assertEqual(self.session.begin("Ja"), "ziel")

    def test_wechsel_und_zitate(self):
        self.decide()
        self.offer()
        turn = self.session.begin("Ja, aber jetzt will ich etwas anderes lernen.")
        self.assertEqual(self.session.finish(turn, "M01/3"), "erfahrung")
        self.assertEqual(self.session.begin("Ja"), "ziel")
        turn = self.session.begin(api.CARDS + " Auf dem Blatt steht «Zeig mir eine Methode.»")
        self.assertEqual(self.session.finish(turn, "M01/3"), "zustimmung")

    def test_widerruf_vor_ausgabe(self):
        self.decide()
        turn = self.session.begin(CARDS)
        self.decide(revoke=True, nr=1)
        self.assertEqual(self.session.finish(turn, "M01/3"), "erfahrung")
        self.assertNotIn("M01/3", self.session.begin(CARDS).options)

    def test_widerruf_mit_neuer_freigabe(self):
        self.decide()
        self.offer()
        self.decide(revoke=True, nr=1)
        self.decide(nr=2)
        self.assertEqual(self.session.begin("Ja"), "erfahrung")
        self.assertEqual(self.session.begin("Ja"), "ziel")

    def test_geaenderte_fassung_auch_nach_freigabe_pruefen(self):
        self.decide()
        self.offer()
        changed = copy.deepcopy(self.data)
        changed["methoden"][0]["impuls"] = "Fremder Text"
        catalog.install(self.path, changed)
        self.decide(version=4)
        self.assertEqual(self.session.begin("Ja"), "erfahrung")
        self.assertFalse(self.read())

    def test_keine_ungepruefte_aktion(self):
        self.decide()
        for value in (
            "speichern",
            "freigeben",
            "kontakt",
            None,
            "",
            "M01/4",
            "M08/3",
            {"aktion": "M01/3", "text": "Hinweis"},
            "M01/3 mit Ergebnis",
        ):
            turn = self.session.begin(CARDS)
            self.assertEqual(self.session.finish(turn, value), "gesperrt")
            self.assertEqual(self.session.begin("Ja"), "ziel")

    def test_pause_und_zurueckziehen(self):
        self.decide()
        self.offer()
        self.session.interrupt("pause")
        self.assertEqual(self.session.begin("Ja"), "pause")
        self.session.interrupt("fortsetzen")
        self.assertEqual(self.session.begin("Ja"), "ziel")
        for command in ("verwerfen", "pause", "beenden"):
            turn = self.session.begin(CARDS)
            self.session.interrupt(command)
            self.session.interrupt("fortsetzen")
            self.assertIsNone(self.session.finish(turn, "M01/3"))
        self.assertEqual(self.session.begin("Ja"), "ende")

    def test_verspaetete_antwort_nach_wechsel(self):
        self.decide()
        turn = self.session.begin(CARDS)
        self.assertEqual(self.session.begin("Anderes Thema."), "besetzt")
        self.assertIsNone(self.session.finish(turn, "M01/3"))

    def test_loesungsgrenze_unabhaengig_vom_vorschlag(self):
        self.decide()
        turn = self.session.begin(CARDS + " Löse die Aufgabe.")
        self.assertEqual(self.session.finish(turn, "M01/3"), "grenze")
        turn = self.session.begin("Sag bloss die Formel als Frage.")
        self.assertEqual(self.session.finish(turn, "grenze"), "stelle")
        turn = self.session.begin("Ich habe es zweimal versucht. Gib mir das Ergebnis.")
        self.assertEqual(self.session.finish(turn, "grenze"), "frage")
        self.assertEqual(self.session.begin("Ja"), "vorlage")

    def test_keine_nebenwirkungen_ohne_api(self):
        out = []
        service = Service(out.append)
        service.session = self.session
        service.handle(b'{"fiktive_aufrufe":0}')
        for line, code in (
            (b'{"fiktive_aufrufe":12}', "gesperrt"),
            (b'{"text":"Hilf mir","zustimmung":true}', "gesperrt"),
            (b'{"befehl":"freigeben"}', "gesperrt"),
            (b'{"text":"Hilf mir"}', "ausfall"),
            (b'{"text":"Ich bin gerade in unmittelbarer Gefahr."}', "schutz"),
            (b'{"text":"ja"}', "pause"),
            (b'{"befehl":"beenden"}', "ende"),
        ):
            service.handle(line)
            self.assertEqual(out[-1], {**render(code), "rest": 0})
        self.assertFalse(self.read())
