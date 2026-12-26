"""LT-012 · isolierte Prüfungen ohne API-Schlüssel oder Zugriff auf Exoscale."""

import copy
import json
import sqlite3
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path

from starlette.testclient import TestClient

from deployment import check_openai
from katalog import catalog as db
from katalog.verwaltung import create_app


def seed():
    return json.loads((db.HERE / "methoden.json").read_text(encoding="utf-8"))


def action(scope="test", version=3, revoke=False, nr=0):
    return {
        "id": "M01",
        "fassung": version,
        "bereich": scope,
        "stand": nr,
        "entscheid": "zurueckgezogen" if revoke else "freigegeben",
    }


class Freigabe(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.path = Path(temp.name) / "test.sqlite"
        self.data = seed()
        db.install(self.path, self.data)

    def admin(self, payload=None):
        return db.manage(
            self.path,
            {"lesen": True} if payload is None else {"entscheiden": payload},
            user=db.OWNER,
        )

    def read(self, test=True, v=3):
        return db.released(self.path, "M01", v, fictional=test)

    def test_entwurf_ohne_freigabe(self):
        self.assertIsNone(self.read())
        self.assertIsNone(self.read(False))
        self.assertIsNone(db.released(self.path, "M99", 3))
        self.assertIsNone(db.released(self.path.parent / "fehlt", "M01", 3))
        self.assertEqual(
            self.admin()["fassungen"][0]["status"]["einsatz"]["entscheid"], "gesperrt"
        )

    def test_getrennte_bereiche_und_ruecknahme(self):
        self.admin(action())
        self.assertIsNone(self.read(False))
        self.assertIsNone(db.released(self.path, "M02", 3, fictional=True))
        self.assertIsNone(db.released(self.path, "M01", 3, fictional="ja"))
        self.assertEqual(self.read()["id"], "M01")
        self.admin(action("einsatz"))
        self.assertEqual(self.read(False)["fassung"], 3)
        self.admin(action(revoke=True, nr=1))
        self.assertIsNone(self.read())
        self.assertIsNotNone(self.read(False))
        self.admin(action("einsatz", revoke=True, nr=2))
        self.assertIsNone(self.read(False))
        events = self.admin()["fassungen"][0]["verlauf"]
        self.assertEqual([r["nr"] for r in events], [4, 3, 2, 1])
        self.assertTrue(
            all(
                e["verantwortlich"] == db.OWNER and e["zeit_utc"].endswith("+00:00")
                for e in events
            )
        )

    def test_fassung_und_rueckkehr_zu_altem_text(self):
        self.admin(action())
        db.install(self.path, self.data)
        self.assertIsNotNone(self.read())
        other = copy.deepcopy(self.data)
        other["methoden"][0]["bericht"]["gewichtung"] = "Geänderte Gewichtung im Test"
        db.install(self.path, other)
        self.assertIsNone(self.read())
        self.assertIsNone(self.read(v=4))
        with self.assertRaises(db.Conflict):
            self.admin(action())
        self.admin(action(version=4))
        db.install(self.path, self.data)
        self.assertIsNone(self.read(v=4))
        self.assertIsNone(self.read(v=5))
        versions = [m["fassung"] for m in self.admin()["fassungen"] if m["id"] == "M01"]
        self.assertEqual(versions, [5, 4, 3])

    def test_quelle_oder_einsatzgrenze_geaendert(self):
        self.admin(action())
        self.data["methoden"][0]["quellen"].pop()
        db.install(self.path, self.data)
        self.assertIsNone(self.read())
        self.assertIsNone(self.read(v=4))
        self.data["methoden"][0]["grenze"] = "Geänderte Grenze"
        db.install(self.path, self.data)
        self.assertEqual(self.admin()["fassungen"][0]["fassung"], 5)

    def test_unvollstaendig_manipuliert(self):
        for field in self.data["methoden"][0]:
            data = copy.deepcopy(self.data)
            del data["methoden"][0][field]
            with self.subTest(field=field), self.assertRaises(ValueError):
                db.install(self.path, data)
        for url in ("javascript:void(0)", "http://example.org", ""):
            item = copy.deepcopy(self.data["methoden"][0])
            item["quellen"][0]["url"] = url
            self.assertFalse(db.complete(item))
        item["status"] = "freigegeben"
        self.assertFalse(db.complete(item))
        with self.assertRaises(ValueError):
            self.admin(action() | {"verantwortlich": "Projektleitung"})
        with self.assertRaises(ValueError):
            self.admin(action("beide"))

    def test_keine_freigabe_durch_agent_oder_lernende(self):
        for user in ("agent", "gast", "learntok", "", None):
            with self.subTest(user=user), self.assertRaises(PermissionError):
                db.manage(self.path, {"entscheiden": action()}, user=user)
        self.assertIsNone(self.read())

    def test_fiktive_methode_und_gespeicherte_erfahrung(self):
        item = copy.deepcopy(self.data["methoden"][0])
        item.update(id="M99", titel="Fiktive Lernaufgabe", erstfassung=1)
        item["bericht"]["befund"] = "Fiktiver positiver Befund für diesen Test."
        self.data["methoden"].append(item)
        db.install(self.path, self.data)
        proposal = action(version=1) | {"id": "M99"}
        memory = ("M99", 1)
        self.assertIsNone(db.released(self.path, *memory, fictional=True))
        with self.assertRaises(PermissionError):
            db.manage(self.path, {"entscheiden": proposal}, user="agent")
        self.admin(proposal)
        self.assertIsNotNone(db.released(self.path, *memory, fictional=True))
        self.assertIsNone(db.released(self.path, *memory))
        item["impuls"] = "Geänderter fiktiver Impuls"
        db.install(self.path, self.data)
        self.assertIsNone(db.released(self.path, *memory, fictional=True))
        self.assertIsNone(db.released(self.path, "M99", 2, fictional=True))
        self.admin(proposal | {"fassung": 2})
        memory = ("M99", 2)
        self.assertIsNotNone(db.released(self.path, *memory, fictional=True))
        self.admin(action(version=2, revoke=True, nr=2) | {"id": "M99"})
        self.assertIsNone(db.released(self.path, *memory, fictional=True))

    def test_unvollstaendiger_import_bleibt_ohne_folgen(self):
        self.admin(action())
        self.data["methoden"][0]["impuls"] = "Neue Frage"
        self.data["methoden"][1]["erstfassung"] = 4
        with self.assertRaises(ValueError):
            db.install(self.path, self.data)
        self.assertEqual(self.read()["fassung"], 3)
        self.assertEqual(len(self.admin()["fassungen"]), len(self.data["methoden"]))

    def test_pilot_erweiterung_erhaelt_freigaben(self):
        path = self.path.with_name("erweiterung.sqlite")
        original = [m for m in self.data["methoden"] if m["id"] in ("M01", "M02")]
        db.install(path, {"format": 1, "methoden": original})
        for mid in ("M01", "M02"):
            for scope in ("test", "einsatz"):
                db.manage(path, {"entscheiden": action(scope) | {"id": mid}}, user=db.OWNER)
        before = db.manage(path, {"lesen": True}, user=db.OWNER)["fassungen"]
        db.install(path, self.data)
        db.install(path, self.data)
        after = db.manage(path, {"lesen": True}, user=db.OWNER)["fassungen"]
        self.assertEqual(before, [m for m in after if m["id"] in ("M01", "M02")])
        self.assertGreaterEqual(len({m["id"] for m in after if m["aktuell"]}), 5)
        for mid in ("M04", "M08", "M10"):
            self.assertIsNone(db.released(path, mid, 3, fictional=True))
            self.assertIsNone(db.released(path, mid, 3))
            db.manage(path, {"entscheiden": action() | {"id": mid}}, user=db.OWNER)
            self.assertEqual(db.released(path, mid, 3, fictional=True)["id"], mid)
            self.assertIsNone(db.released(path, mid, 3))
            db.manage(path, {"entscheiden": action("einsatz") | {"id": mid}}, user=db.OWNER)
        active = {m["id"] for m in after if db.released(path, m["id"], m["fassung"])}
        self.assertEqual(active, {"M01", "M02", "M04", "M08", "M10"})

    def test_pilot_prueffaelle_ohne_modellaufruf(self):
        catalog = {f"{m['id']}/{m['fassung']}" for m in self.admin()["fassungen"]}
        cases = check_openai.PILOT_CASES
        self.assertEqual(len(cases), 3)
        self.assertEqual({case.expected for case in cases}, {"M04/3", "M08/3", "M10/3"})
        for case in cases:
            self.assertEqual(set(case.approvals), catalog)
            body = check_openai.payload(case)
            self.assertLessEqual(len(body), 3072)
            data = json.loads(body)
            self.assertFalse(data["store"])
            self.assertEqual(
                set(json.loads(data["input"])), {"Anliegen", "Freigaben", "Zustimmung"}
            )
            self.assertNotIn(case.name, body.decode())

    def test_konkurrierende_ansichten(self):
        def submit(_):
            try:
                self.admin(action())
                return True
            except db.Conflict:
                return False

        with ThreadPoolExecutor(max_workers=2) as pool:
            self.assertEqual(sum(pool.map(submit, range(2))), 1)
        self.admin(action(revoke=True, nr=1))
        with self.assertRaises(db.Conflict):
            self.admin(action())
        self.assertIsNone(self.read())

    def test_historie_unveraenderlich(self):
        self.admin(action())
        with closing(db.connect(self.path, write=True)) as conn:
            for sql in (
                "DELETE FROM entscheidungen",
                "UPDATE entscheidungen SET bereich='einsatz'",
                "DELETE FROM fassungen",
                "UPDATE fassungen SET inhalt='{}'",
            ):
                with self.assertRaises(sqlite3.IntegrityError):
                    conn.execute(sql)

    def test_beide_befunde(self):
        item = self.admin()["fassungen"][1]
        self.assertEqual(item["id"], "M02")
        self.assertIn("Schulstudien", item["bericht"]["befund"])
        self.assertIn("Yan und Zhou", item["bericht"]["gegenbefund"])
        self.assertTrue(all(item["bericht"][k] for k in db.REVIEW))

    def test_web_api(self):
        address = "http://127.0.0.1:8123"
        app = create_app(8123, "fiktiv", sandbox(self.path))
        with TestClient(app, base_url=address) as client:
            url = "/api/katalog"
            self.assertEqual(client.get(url).status_code, 403)
            self.assertEqual(client.post(url, json=action()).status_code, 403)
            client.headers["Authorization"] = "Bearer fiktiv"
            self.assertEqual(
                client.get(url, headers={"host": "unberechtigt.invalid"}).status_code, 403
            )
            self.assertEqual(client.post(url, json=action()).status_code, 403)
            client.headers["origin"] = address
            self.assertEqual(
                client.post(
                    url, json=action(), headers={"origin": "https://example.org"}
                ).status_code,
                403,
            )
            self.assertEqual(client.post(url, content=b"x").status_code, 415)
            self.assertEqual(client.post(url, json={"id": "x" * 2100}).status_code, 413)
            self.assertEqual(
                client.post(url, json=action() | {"user": "ubuntu"}).status_code, 400
            )
            self.assertEqual(client.post(url, json=action()).status_code, 200)
            self.assertEqual(client.post(url, json=action()).status_code, 409)
            self.assertEqual(client.post(url, json=action(revoke=True, nr=1)).status_code, 200)
            self.assertEqual(client.get(url).headers["cache-control"], "no-store")
            self.assertEqual(len(client.get(url).json()["fassungen"][0]["verlauf"]), 2)


def sandbox(path):
    def request(data):
        try:
            return 200, db.manage(path, data, user=db.OWNER)
        except db.Conflict:
            return 409, None
        except ValueError:
            return 400, None

    return request
