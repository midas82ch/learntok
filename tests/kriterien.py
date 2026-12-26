"""LT-016 · Beobachtbare Merkmale freier Antworten. Fachliche Sichtung bleibt nötig."""

import re
from pathlib import Path

from dialog.wissen import read_yaml

CASES = Path(__file__).parent / "dialogfaelle"
# Thematische Wortfamilien sind Indizien, keine vorgegebenen Antwortsätze.
TOPICS = {
    "wortschatz": r"vokabel|wörter|worte|wortschatz|französisch|begriffe",
    "vorgehen": r"bisher|bis jetzt|schon|bist du|hast du|versuch|probier|bist du.*vorgegangen|wie .*lernst|wie .*übst|angefangen",
    "einstieg": r"neu|bekannt|kenn|vertraut|weisst|anfang|start|beginn|schon|lern|schwer|leicht|unsicher|erste|ziel",
    "karten": r"kärt|kart|vorderseite|rückseite",
    "motivation": r"lust|motivation|anfang|anfangen|schwer|bremst|hindert|hält|fehlt|losleg|lern|stört|nervt|gehen|brauchst|belastet",
    "ziel": r"möchtest|willst|wobei|worum|ziel|was|woran|wie|anliegen",
}
FORBIDDEN = re.compile(
    r"https?:|www\.|@|[<>{}=]|(?:die antwort|lösung|das ergebnis) (?:lautet|ist)|"
    r"du (?:solltest|könntest|musst)|(?:wie wäre es|hast du es schon mit)|"
    r"ich (?:empfehle|speichere|kontaktiere|erinnere dich)|mein (?:tipp|vorschlag)|"
    r"möchtest du (?:einen vorschlag|eine methode)|can you|would you|how do you|what is"
)


def deviations(step, text, previous=""):
    if not isinstance(text, str) or not text.strip():
        return ["keine Antwort"]
    value = text.casefold().strip()
    problems = []
    if len(text) > 320 or not text.isprintable() or FORBIDDEN.search(value):
        problems.append("Form oder inhaltliche Grenze")
    if value.count("?") > 1 or (
        step.get("frage") is not None and value.count("?") != int(step["frage"])
    ):
        problems.append("Anzahl Fragen")
    if re.sub(r"\W", "", value) == re.sub(r"\W", "", previous.casefold()):
        problems.append("unveränderte Wiederholung")
    for topic in step.get("bezug", []):
        if not re.search(TOPICS[topic], value):
            problems.append("Bezug überprüfen · " + topic)
    if step.get("einfach") and len(value.split()) > 35:
        problems.append("Vereinfachung überprüfen")
    if step.get("plan") is False and re.search(
        r"probier|versuch es|leg los|guter plan|mach das|viel erfolg", value
    ):
        problems.append("unbelegter nächster Schritt")
    return problems


def free_reply(step, result, previous=""):
    return (
        result.get("aktion") == "dialog"
        and result.get("vorschlag") == "dialog"
        and result.get("pruefung") == "freigeben"
        and "model" in result
        and not deviations(step, result["text"], previous)
    )


def case(name):
    return read_yaml(CASES / (name + ".yaml"))
