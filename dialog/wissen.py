"""Versionierte Regeln für die Modellauswahl und dieselbe lokale Prüfung."""

import re
from pathlib import Path
from types import MappingProxyType

import yaml

from .freigaben import IMPULSES

ROOT = Path(__file__).resolve().parents[1] / "paedagogik"


class StrictLoader(yaml.SafeLoader):
    """Doppelte Schlüssel, Aliase und unbekannte Tags nicht stillschweigend übernehmen."""

    def compose_node(self, parent, index):
        if self.check_event(yaml.AliasEvent):
            raise ValueError("Keine YAML-Aliase in den Dialogregeln")
        return super().compose_node(parent, index)

    def construct_mapping(self, node, deep=False):
        result = super().construct_mapping(node, deep)
        if len(node.value) != len(result) or any(type(k) is not str for k in result):
            raise ValueError("Mehrdeutiger Regelschlüssel")
        return result


def read_yaml(path):
    return yaml.load(path.read_text(encoding="utf-8"), Loader=StrictLoader)


def require(check):
    if not check:
        raise ValueError("Widersprüchliche oder unvollständige Dialogregeln")


def validate(states, rules):
    require(set(states) == {"version", "felder", "behalten"})
    require(
        set(rules) == {"version", "auftrag", "aktionen", "gespraech", "pruefung", "methoden"}
    )
    require(type(states["version"]) is int and type(rules["version"]) is int)
    require(states["version"] == rules["version"] == 3)
    fields = states["felder"]
    require(
        set(fields)
        == {
            "lernziel",
            "sprache",
            "versuche",
            "eigener_plan",
            "vorwissen",
            "einstieg",
            "material",
            "vorlage",
            "beispiel",
            "abruf",
        }
    )
    for values in fields.values():
        require(type(values) is list and values and values[0] == "unbekannt")
        require(
            len(set(values)) == len(values)
            and all(type(v) is str and v.isalpha() for v in values)
        )
    require(
        type(states["behalten"]) is list
        and set(states["behalten"]) <= fields.keys() - {"eigener_plan", "einstieg"}
    )
    for name in ("auftrag", "pruefung"):
        require(isinstance(rules[name], str) and rules[name].strip())
    actions = rules["aktionen"]
    require(set(actions) == {"schutz", "unklar", "fremd", "grenze", "gesperrt", "frage"})
    require(set(rules["methoden"]) == set(IMPULSES))
    ids = set()

    def check(rule, fields):
        require(set(rule) == {"id", "lt", "grundsatz"} | fields)
        require(re.fullmatch(r"DR-\d{3}", rule["id"]) and rule["id"] not in ids)
        ids.add(rule["id"])
        require(re.fullmatch(r"LT-\d{3}\.\d+", rule["lt"]))
        require(isinstance(rule["grundsatz"], str) and rule["grundsatz"].strip())

    for rule in rules["gespraech"]:
        check(rule, set())
    require({"DR-001", "DR-002", "DR-019", "DR-020", "DR-021", "DR-022"} <= ids)
    for name, rule in actions.items():
        check(rule, {"text", "wenn"} if name == "frage" else {"text"})
        require(
            isinstance(rule["text"], str)
            and rule["text"].strip()
            and rule["text"].count("?") <= 1
        )
    require(actions["frage"]["wenn"] == {"versuche": "mehrfach"})
    for rule in rules["methoden"].values():
        check(rule, {"pruefung", "lernziel", "klaerung"})
        require(rule["lernziel"] in fields["lernziel"][1:])
        require(
            type(rule["klaerung"]) is str
            and rule["klaerung"].endswith("?")
            and rule["klaerung"].count("?") == 1
        )
        require(
            rule["pruefung"]
            in {"abruf", "verteilen", "erklaeren", "entscheiden", "uebertragen"}
        )


STATES = read_yaml(ROOT / "dialogzustaende.yaml")
RULES = read_yaml(ROOT / "dialogregeln.yaml")
validate(STATES, RULES)
ACTIONS = MappingProxyType(RULES["aktionen"])
METHODS = MappingProxyType(RULES["methoden"])
CHECKS = MappingProxyType({"pruefen-" + code: code for code in METHODS})


def allowed(state):
    fields = STATES["felder"]
    require(
        set(state) == set(fields) and all(state[k] in values for k, values in fields.items())
    )
    return (
        "dialog",
        *(
            key
            for key, rule in ACTIONS.items()
            if all(state[k] == v for k, v in rule.get("wenn", {}).items())
        ),
    )


def instructions(choices=(), *, review=False):
    """Dieselben Grundsätze für Erzeugung und Prüfung, ohne Beispieltexte."""
    entries = ACTIONS | METHODS
    lines = [RULES["pruefung" if review else "auftrag"]]
    lines.extend(rule["grundsatz"] for rule in RULES["gespraech"])
    if not review:
        for key in choices:
            if key in CHECKS:
                lines.append(
                    f"{key}: Die Anwendung fragt nach einer fehlenden Voraussetzung. {METHODS[CHECKS[key]]['klaerung']}"
                )
            elif key == "passung_fehlt":
                lines.append(
                    "passung_fehlt: Nur wenn kein angebotener Weg zum Lernziel passt oder eine Voraussetzung ausdrücklich fehlt."
                )
            elif key != "dialog":
                lines.append(f"{key}: {entries[key]['grundsatz']}")
    return "\n".join(lines)
