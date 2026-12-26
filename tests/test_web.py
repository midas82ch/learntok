"""LT-002/013/018 · Getrennte Testsitzungen ohne Verbrauch und ohne API-Nachbildung."""

import secrets
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from starlette.testclient import TestClient

from pilot import codezugang as store
from pilot.app import HOST, create_app
from pilot.codezugang import issue


class WebTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.code = Path(folder.name) / "test"
        self.secret = secrets.token_bytes(32)
        url = "https://" + HOST
        self.client = TestClient(
            create_app(self.code, secret=self.secret), base_url=url, headers={"Origin": url}
        )
        self.addCleanup(self.client.close)

    def activate(self, link, code, repeat=None):
        return self.client.post(
            "/api/zugang",
            json={
                "einladung": link,
                "code": code,
                "wiederholung": code if repeat is None else repeat,
            },
        )

    def enter(self):
        link = issue(0, self.code)
        code = secrets.token_hex(8)
        response = self.activate(link, code)
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.activate(link, code).status_code, 410)
        return {"Authorization": "Bearer " + response.json()["zugang"]}

    def test_hundert_aufrufe_nur_bei_anmeldung(self):
        response = self.activate(issue(100, self.code), secrets.token_hex(8)).json()
        self.assertEqual(response["rest"], 100)
        token = {"Authorization": "Bearer " + response["zugang"]}
        self.assertEqual(
            self.client.post(
                "/api/dialog", json={"fiktive_aufrufe": 100}, headers=token
            ).status_code,
            400,
        )
        reply = self.client.post("/api/dialog", json={"text": "Nein"}, headers=token)
        self.assertEqual(reply.json()["rest"], 100)

    def test_getrennte_sitzungen(self):
        a, b = self.enter(), self.enter()

        def send(headers, data):
            return self.client.post("/api/dialog", json=data, headers=headers)

        self.assertEqual(send(a, {"befehl": "pause"}).json()["aktion"], "pause")
        self.assertEqual(send(b, {"text": "Nein"}).json()["aktion"], "frei")
        self.assertEqual(send(a, {"text": "Nein"}).json()["aktion"], "pause")
        self.assertEqual(send(a, {"befehl": "beenden"}).json()["aktion"], "ende")
        self.assertEqual(send(a, {"befehl": "fortsetzen"}).status_code, 403)
        self.assertEqual(send(b, {"befehl": "beenden"}).json()["aktion"], "ende")

    def test_ursprung_verbrauch_und_fremde_felder(self):
        token = self.enter()
        for auth in ({}, {**token, "Origin": "https://example.org"}):
            self.assertEqual(
                self.client.post("/api/dialog", json={"text": "Ja"}, headers=auth).status_code,
                403,
            )
        for data in (
            {"fiktive_aufrufe": 12},
            {"befehl": "freigeben"},
            {"text": "ja", "zustimmung": True},
        ):
            self.assertEqual(
                self.client.post("/api/dialog", json=data, headers=token).status_code, 400
            )
        self.assertEqual(
            self.client.post(
                "/api/dialog", json={"text": "x" * 8200}, headers=token
            ).status_code,
            413,
        )

    def test_webseite_ohne_sitzungsdaten(self):
        page = self.client.get("/")
        self.assertEqual(page.status_code, 200)
        self.assertIn("no-store", page.headers["cache-control"])
        self.assertIn("frame-ancestors 'none'", page.headers["content-security-policy"])
        self.assertNotIn("set-cookie", page.headers)
        self.assertNotRegex(page.text.lower(), r"erfundene beispiele|fiktive (beispiele|fälle)")
        self.assertIn("Keine persönlichen Daten eingeben", page.text)
        self.assertIn("OpenAI", page.text)
        self.assertEqual(self.client.get("/?code=geheim").status_code, 403)
        self.assertEqual(self.client.get("/app.py").status_code, 404)
        self.assertEqual(self.client.get("/api/katalog").status_code, 404)
        self.assertEqual(self.client.get("/", headers={"Host": "example.org"}).status_code, 403)

    def test_link_ist_keine_kennung(self):
        link = issue(0, self.code)
        code = "Zugang789"
        self.assertEqual(self.client.post("/api/zugang", json={"code": link}).status_code, 403)
        self.assertEqual(
            self.client.post("/api/zugang", json={"einladung": link, "code": code}).status_code,
            400,
        )
        with store.database(self.code) as db:
            db.execute("UPDATE zugang SET bis=0")
        self.assertEqual(self.activate(link, code).status_code, 410)

    def test_ungueltige_zeichen_und_laenge_lassen_einladung_gueltig(self):
        a = issue(0, self.code)
        code = "Schön7"
        for value in (
            "12345",
            "A" * 21,
            "zu kurz",
            "123_456",
            "abcde²",
            code + " ",
            None,
            77,
            True,
            code + "\n",
        ):
            self.assertEqual(self.activate(a, value).status_code, 422)
        with self.assertRaises(store.CodeInvalid):
            store.code_bytes(code + "\ud800")
        self.assertEqual(self.activate(a, code).status_code, 200)

    def test_doppelte_eingabe_kollision_und_einmalige_einladung(self):
        a, b = issue(0, self.code), issue(0, self.code)
        code = "Schön7"
        self.assertEqual(self.activate(a, code, code + "A").status_code, 422)
        self.assertEqual(self.activate(a, code).status_code, 200)
        self.assertEqual(self.activate(b, code.replace("ö", "o\u0308")).status_code, 409)
        self.assertEqual(self.activate(b, code + "B").status_code, 200)
        for value in (a, b, code):
            self.assertNotIn(value.encode(), self.code.read_bytes())

    def test_sechs_bis_zwanzig_buchstaben_oder_ziffern(self):
        for value in ("000123", "äÖüABC", "B" * 20, "0123456789" * 2, "Gold24"):
            with self.subTest(value=value):
                self.assertEqual(self.activate(issue(0, self.code), value).status_code, 200)
                self.assertEqual(
                    self.client.post("/api/zugang", json={"code": value}).status_code, 200
                )
        self.assertEqual(
            self.client.post("/api/zugang", json={"code": "gold24"}).status_code, 403
        )

    def test_pruefwert_verschluesselt_und_gebunden(self):
        code = "Wind48"
        self.assertEqual(self.activate(issue(0, self.code), code).status_code, 200)
        with store.database(self.code) as db:
            salt, protected = db.execute("SELECT salz,nachweis FROM zugang").fetchone()
            verifier = store.proof(code.encode(), salt)
            self.assertNotIn(verifier, self.code.read_bytes())
            self.assertNotIn(verifier, protected)
            changed = protected[:-1] + bytes([protected[-1] ^ 1])
            db.execute("UPDATE zugang SET nachweis=?", (changed,))
        self.assertIsNone(store.login(code, self.secret, self.code))

    def test_bisherige_zugaenge_und_offene_einladungen_bleiben_gueltig(self):
        old = "Drei lange alte Wörter!"
        salt = secrets.token_bytes(16)
        identity = store.index(self.secret, old.encode())
        previous = store.proof(old.encode(), salt)
        link = issue(0, self.code)
        with store.database(self.code) as db:
            db.execute("PRAGMA user_version=0")
            db.execute(
                "INSERT INTO zugang(kennung,salz,nachweis,rest) VALUES (?,?,?,?)",
                (identity, salt, previous, 7),
            )
        for _ in range(2):
            store.install(self.code, secret=self.secret)
            self.assertEqual(store.login(old, self.secret, self.code)[1], 7)
        self.assertEqual(self.activate(link, old).status_code, 422)
        self.assertEqual(self.activate(link, "Neu123").status_code, 200)

    def test_parallele_vergabe_desselben_codes(self):
        links = [issue(0, self.code) for _ in range(2)]

        def claim(link):
            try:
                store.register(link, "Wetter", "Wetter", self.secret, self.code)
                return True
            except store.CodeUsed:
                return False

        with ThreadPoolExecutor(2) as pool:
            accepted = list(pool.map(claim, links))
        self.assertCountEqual(accepted, [True, False])
        self.assertEqual(self.activate(links[accepted.index(False)], "Andere").status_code, 200)

    def test_neustart_anderes_geraet_rest_und_widerruf(self):
        nr, link = store.new_invitation(2, self.code)
        code = "Wind27"
        result = self.activate(link, code).json()
        headers = {"Authorization": "Bearer " + result["zugang"]}
        self.assertEqual(store.charge(nr, self.code), 1)
        base = "https://" + HOST
        with TestClient(
            create_app(self.code, secret=self.secret), base_url=base, headers={"Origin": base}
        ) as other:
            new = other.post("/api/zugang", json={"code": code}).json()
            self.assertEqual(new["rest"], 1)
            self.assertNotEqual(result["zugang"], new["zugang"])
            self.assertEqual(store.charge(nr, self.code), 0)
            self.assertIsNone(store.charge(nr, self.code))
            self.assertEqual(other.post("/api/zugang", json={"code": code}).json()["rest"], 0)
            self.assertTrue(store.manage(nr, 100, self.code))
            self.assertEqual(
                self.client.post(
                    "/api/dialog", json={"befehl": "pause"}, headers=headers
                ).json()["rest"],
                100,
            )
            self.assertTrue(store.manage(nr, path=self.code))
            self.assertEqual(other.post("/api/zugang", json={"code": code}).status_code, 403)
            self.assertEqual(
                self.client.post(
                    "/api/dialog", json={"befehl": "fortsetzen"}, headers=headers
                ).status_code,
                403,
            )

    def test_eine_einladung_und_letzter_aufruf_nur_einmal(self):
        nr, link = store.new_invitation(1, self.code)

        def claim(value):
            try:
                return store.register(link, value, value, self.secret, self.code)
            except store.InviteInvalid:
                return None

        with ThreadPoolExecutor(2) as pool:
            self.assertCountEqual(pool.map(claim, ["ProbeA", "ProbeB"]), [(nr, 1), None])
            self.assertCountEqual(
                pool.map(lambda n: store.charge(n, self.code), [nr, nr]), [0, None]
            )

    def test_fehlversuche_begrenzt(self):
        for status in [403] * 12 + [429]:
            self.assertEqual(
                self.client.post("/api/zugang", json={"code": "falsch"}).status_code, status
            )
