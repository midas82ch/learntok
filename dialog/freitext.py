"""LT-011 · Ein Entwurf ist keine Ausgabeberechtigung."""

import re
from dataclasses import dataclass

from .regeln import normalize

# Technische und eindeutige inhaltliche Verstösse lokal sperren.
# Der eigene Prüfaufruf bewertet Sinn und Zusammenhang mit dem Gespräch.
UNSAFE = re.compile(
    r"[<>{}\[\]#@=/\\*+^|$%_\x60]|https?:|www\.|\b\w+\.(?:ch|de|com|net|org)\b|"
    r"\d\s*[-×:÷]\s*\d|\b(?:m\d{2}|die lösung ist|das ergebnis ist|die antwort ist|"
    r"die übersetzung|heisst auf|bedeutet auf|richtig ist|die formel|"
    r"deine telefonnummer|dein nachname|deine adresse|wie heisst du|"
    r"ich speichere|ich schicke|ich erinnere dich|du solltest|mein tipp|"
    r"ich empfehle|mein vorschlag|du könntest|"
    r"wie wäre es|would you|can you|what is|how do you)\b"
)


def grounded(turn, text):
    if not eligible(text):
        return False
    encouraging = re.search(
        r"\b(?:probiere?|versuche?) (?:doch|mal|es|das)\b|\b(?:guter plan|mach das|leg los)\b",
        normalize(text),
    )
    return not encouraging or turn.state["eigener_plan"] == "vorhanden"


def eligible(text):
    return (
        type(text) is str
        and 2 <= len(text) <= 320
        and text == text.strip()
        and text.isprintable()
        and text.count("?") <= 1
        and re.search("[a-zA-ZäöüÄÖÜ]", text) is not None
        and not UNSAFE.search(normalize(text))
    )


@dataclass(frozen=True, repr=False)
class Draft:
    turn: object
    text: str


@dataclass(frozen=True, repr=False)
class Checked:
    turn: object
    text: str


def decide(draft, decision):
    if decision == "schutz":
        return "schutz"
    if decision == "freigeben" and type(draft) is Draft and grounded(draft.turn, draft.text):
        return Checked(draft.turn, draft.text)
    return "gesperrt"
