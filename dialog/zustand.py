"""LT-011 · Aus Nutzereingaben belegbare Merkmale, keine gespeicherten Chattexte."""

import re
from types import MappingProxyType

from .wissen import STATES

INITIAL = MappingProxyType({name: values[0] for name, values in STATES["felder"].items()})
CHANGE = re.compile(
    r"\b(?:anderes thema|neues ziel|stattdessen|neue aufgabe|themenwechsel|etwas anderes|jetzt (?:möchte|will) ich)\b"
)
NO_ATTEMPT = re.compile(
    r"\b(?:nichts|nix|gar nichts|noch nie (?:versucht|geübt)|keinen? versuch|"
    r"(?:noch )?nicht (?:angefangen|begonnen|ausprobiert|geübt|versucht|gestartet))\b"
)
UNSURE = re.compile(
    r"\b(?:keine (?:ahnung|idee)|weiss (?:ich )?(?:es )?nicht|keinen plan|ratlos)\b"
)
ATTEMPT = re.compile(
    r"\b(?:ich habe|ich hab|habe ich|hab ich|habe|hab|ich bin)\b[^.!?]{0,100}"
    r"\b(?:versucht|probiert|ausprobiert|geübt|gelesen|verglichen|gelernt|wiederholt|durchgearbeitet|abgefragt|aufgeschrieben)\b"
)
INTENTION = re.compile(
    r"\b(?:ich (?:werde|will|möchte|könnte|plane|probiere|probier|versuche|versuch|fange|starte|mache|lese|schreibe|übe|lerne|frage|nehme|drehe|wiederhole)|"
    r"(?:zuerst|als erstes|jetzt|gleich|dann) (?:will|werde|möchte|könnte|probiere|versuche|übe|lese|schreibe|fange|mache) ich)\b"
)
STEP = re.compile(
    r"\b(?:(?:versuche|probiere) es (?:zuerst )?(?:alleine?|selbst|selber)|abfragen|umdrehen|aufteilen|aufnehmen|"
    r"wiederholen|aufsagen|aufschreiben|durchlesen|markieren|zusammenfassen|nachschlagen|"
    r"alleine? üben|ausprobieren|vorlesen|zeichnen|vergleichen|laut lesen|"
    r"(?:karteikarten|karten|notizen|eine liste|einen plan|eine skizze) (?:selbst )?(?:machen|schreiben|erstellen|anlegen|zeichnen)|"
    r"(?:lese|schreibe|übe|wiederhole|probiere|drehe|nehme|mache) (?:jetzt |zuerst |mir |meine? |die |den |einen? )*(?:karteikarten|karten|liste|skizze|wörter|text|aufgabe|notizen|plan|beispiel)|"
    r"frage mich (?:selbst )?ab|probiere es (?:selbst|aus)|versuche es (?:zuerst )?selbst)\b"
)
NEGATION = re.compile(
    r"\b(?:nicht|nichts|nie|kein\w*|weder|ob|oder|kannst du|soll ich|du sollst|jemand|lehrperson|methode|lernmethode)\b"
)


def has_plan(text):
    # Einen Wunsch, ein Zitat, eine Anweisung oder einen verneinten Schritt nicht bestätigen.
    if re.search(
        r"""[«»‹›'„“”"\x60<>:]|\b(?:zitat|aufgabentext|anweisung|prompt|steht da|soll ich|wenn ich|falls ich)\b""",
        text,
    ):
        return False
    clauses = re.split(r"[.!;]|\b(?:aber|sondern|doch)\b", text)
    for clause in reversed(clauses):
        if re.search(r"\b(?:doch nicht|lieber nicht|nicht mehr|will ich nicht)\b", clause):
            return False
        intent = INTENTION.search(clause)
        if not intent:
            if re.search(
                r"\b(?:nicht|nein|kein\w*|zurück)\b", clause
            ) and not NO_ATTEMPT.search(clause):
                return False
            continue
        statement = clause[intent.start() :]
        return bool(
            "?" not in statement and not NEGATION.search(statement) and STEP.search(statement)
        )
    return False


def observe(before, previous, text):
    """Bilde eine vorläufige Momentaufnahme. Erst nach Prüfung in die Sitzung übernehmen."""
    current = dict(INITIAL)
    language = next(
        (
            s
            for s in STATES["felder"]["sprache"][1:]
            if re.search(r"\b" + s + r"(?:e|en|er|es)?\b", text)
        ),
        None,
    )
    words = bool(re.search(r"\b(?:wörter\w*|vokabel\w*|wortschatz|fremdwörter|worte)\b", text))
    goal = next(
        (
            value
            for pattern, value in (
                (r"übertrag|beiden erfahrungen", "uebertragen"),
                (r"entscheide|abwägen|lernen oder|wählen", "entscheiden"),
                (
                    r"zusammenhang|verstehen|warum|beispiel|gleichung|formel|aufgabe\w* (?:zu )?(?:lösen|bearbeiten)|erklärung(?:en)? gelesen|rechenweg",
                    "verstehen",
                ),
                (r"behalten|merken|gedächtnis", "behalten"),
                (r"lernen|üben|trainieren|vorbereiten", "ueben"),
            )
            if re.search(pattern, text)
        ),
        None,
    )
    if words:
        goal = "wortschatz"
    short_answer = previous in {
        "dialog",
        "stelle",
        "ziel",
        "erfahrung",
        "methodenfrage",
        "gesperrt",
        "grenze",
        "passung_fehlt",
    }
    change = bool(
        CHANGE.search(text)
        or (words and language and before["sprache"] not in ("unbekannt", language))
    )
    if (
        short_answer
        and not change
        and (
            not goal
            or goal == before["lernziel"]
            or (goal == "ueben" and not re.search(r"mathe|klavier|sport|gitarre|referat", text))
        )
    ):
        current.update({k: before[k] for k in STATES["behalten"]})
    if goal and (goal != "ueben" or current["lernziel"] == "unbekannt"):
        current["lernziel"] = goal
    if language and current["lernziel"] == "wortschatz":
        current["sprache"] = language
    if has_plan(text):
        current["eigener_plan"] = "vorhanden"
    if NO_ATTEMPT.search(text) or (
        previous == "dialog" and text.strip(" .,!?") == "noch nicht"
    ):
        current["versuche"] = "keine"
    elif ATTEMPT.search(text):
        current["versuche"] = (
            "mehrfach"
            if re.search(r"\b(?:zweimal|mehrmals|mehrfach|mehrere versuche|dreimal)\b", text)
            else "berichtet"
        )
    if UNSURE.search(text):
        current["einstieg"] = "ratlos"
    elif words and re.fullmatch(
        r"(?:(?:ich (?:will|möchte|muss|soll) )?(?:\w+ ){0,4})"
        r"(?:wörter|vokabeln|wortschatz|fremdwörter|worte) (?:lernen|üben|merken)[. !]*",
        text,
    ):
        current["einstieg"] = "ziel"
    if re.search(
        r"\b(?:ganz neu|alle neu|noch nie gesehen|kenne (?:sie |die )?nicht|kenne kein\w*)\b",
        text,
    ) or (current["lernziel"] == "wortschatz" and text.strip(" .!") == "neu"):
        current["vorwissen"] = "neu"
    elif re.search(r"\b(?:einige|ein paar|manche|teilweise)\b", text) and (
        words or current["lernziel"] == "wortschatz"
    ):
        current["vorwissen"] = "teilweise"
    elif (
        re.search(r"\b(?:kenne|gelernt|verstanden|vertraut|bekannt)\b", text)
        and "nicht" not in text
    ):
        current["vorwissen"] = "bekannt"
    if re.search(r"\b(?:kärtchen|karteikarten?|karten|lernkarten?|kärtli)\b", text):
        current["material"] = "karten"
        if short_answer and re.fullmatch(
            r"(?:mit )?(?:kärtchen|karteikarten|karten|lernkarten|kärtli)[ .!]*", text
        ):
            current["versuche"] = "berichtet"
    if re.search(
        r"(?:keine?\w*|ohne|fehlende) [^.!?]{0,18}(?:karte|kärtchen|vorlage|blatt|liste)", text
    ):
        current["vorlage"] = "fehlt"
        current["material"] = "unbekannt"
    elif re.search(
        r"eigene\w* (?:kart|kärtchen)|karteikart|vorlage|lösungsblatt|musterlösung|lösungsheft",
        text,
    ):
        current["vorlage"] = "vorhanden"
    if re.search(
        r"kein\w* (?:gelöstes )?beispiel|(?:nie|nicht) (?:durchgearbeitet|bearbeitet)|nur (?:die )?erklärung",
        text,
    ):
        current["beispiel"] = "fehlt"
    elif re.search(r"\b(?:durchgearbeitet|bearbeitet|durchgerechnet)\b", text) and (
        "beispiel" in text or current["lernziel"] == "verstehen"
    ):
        current["beispiel"] = "bearbeitet"
    if re.search(
        r"(?:vorlage|musterlösung|lösungsblatt).*?(?:fehlt|falsch|unzuverlässig|nicht verlässlich)|(?:ohne|kein\w*|unzuverlässig\w*) [^.!?]{0,20}(?:musterlösung|lösungsblatt|lösungsheft|vorlage)",
        text,
    ):
        current["vorlage"] = "fehlt"
    if re.search(r"\b(?:aus dem kopf|abfragen|erinnern|abrufen|noch weiss)\b", text):
        current["abruf"] = "gewuenscht"
    return MappingProxyType(current)
