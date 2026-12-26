"""LT-001, LT-003, LT-007 und LT-011 · feste deutsche Texte und lokale Prüfungen."""

import re
import unicodedata
from types import MappingProxyType

from .freigaben import IMPULSES
from .wissen import ACTIONS, CHECKS, METHODS

# P01/P03. Bei genannten Karten oder Terminen keine unpassende Rückfrage zum Blatt
# oder zur Verfügbarkeit. Auch diese Varianten enthalten keine Nutzereingabe.
CONTEXTUAL = MappingProxyType(
    {
        "M01/3": "Was fällt dir ein, wenn du die Rückseite der Karte abdeckst?",
        "M02/3": "Wie möchtest du das Üben auf die beiden Tage verteilen?",
        "pruefen-M04/3": "Ich brauche dafür noch eine Angabe. Hast du ein gelöstes Beispiel zum Vergleichen schon selbst durchgearbeitet?",
        "M04/3": "Wähle zwei Schritte aus deinem Beispiel. Wie hängt der zweite mit dem ersten zusammen? Erklär es dir in eigenen Worten und vergleiche danach mit deiner Vorlage.",
    }
)
PURPOSE = MappingProxyType(
    {
        "M01/3": "So merkst du, was dir auch ohne Vorlage einfällt.",
        "M02/3": "So kannst du später prüfen, was dir noch in Erinnerung ist.",
        "M04/3": "So kannst du merken, wo dir der Zusammenhang noch unklar ist.",
        "M08/3": "So kannst du selbst abwägen, welcher Weg heute zu dir passt.",
        "M10/3": "So kannst du herausfinden, was aus deinen Erfahrungen zur neuen Situation passt.",
    }
)

TEXT = MappingProxyType(
    {
        "stelle": "Das ist knifflig. An welcher Stelle kommst du nicht weiter?",
        "ziel": "Was möchtest du nachher selbst können?",
        "erfahrung": "Was hat dir bei etwas Ähnlichem schon geholfen?",
        "kontingent": "Für die Prüfung der Antwort reicht dein Kontingent nicht mehr.",
        "zustimmung": "Möchtest du einen Vorschlag dazu?",
        "frei": "Du entscheidest, wie du weitermachst.",
        "vorlage": "Du könntest fragen «Ich habe … versucht und stecke bei … fest. Kannst du mir helfen, den Auftrag zu verstehen?»",
        "ausfall": "Die Lernbegleitung ist gerade nicht verfügbar.",
        "pause": "Die Sitzung pausiert.",
        "weiter": "Du kannst jetzt weitermachen.",
        "ende": "Die Sitzung ist beendet.",
        "zurueck": "Die Anfrage ist zurückgezogen.",
        "eingabe": "Bitte schreibe eine kurze Nachricht mit höchstens 1’200 Zeichen.",
        "besetzt": "Eine Anfrage läuft noch.",
        **{name: rule["text"] for name, rule in ACTIONS.items()},
        "passung_fehlt": "Dafür habe ich gerade keine passende Lernmethode. Was hat dir bei einer ähnlichen Aufgabe schon geholfen?",
        **{key: METHODS[code]["klaerung"] for key, code in CHECKS.items()},
        **IMPULSES,
        **{"zweck-" + key: value for key, value in PURPOSE.items()},
    }
)

YES = {"ja", "ja bitte", "ja gern", "ja gerne", "gerne", "gern", "ja das möchte ich"}
NO = {"nein", "nein danke", "lieber nicht", "doch nicht", "ich möchte keine methode"}

# Eine klar geäusserte Bitte in der aktuellen Nachricht, keine Textstelle im Material.
REQUEST = re.compile(
    r"(?:^|[.!?]\s+)(?:bitte )?(?:"
    r"(?:zeig|zeige|gib|nenn|nenne|empfiehl|zeigst du|gibst du|nennst du) mir|"
    r"(?:kannst|könntest|würdest) du mir|ich (?:möchte|will|hätte gern|hätte gerne|brauche))"
    r" (?:bitte )?(?:(?:dafür|dazu|hierzu|jetzt|gern|gerne) )*"
    r"eine (?:passende |andere |neue )?(?:lern)?methode\b"
    r"|(?:^|[.!?]\s+)welche (?:lern)?methode (?:passt|empfiehlst du|kann ich)\b"
)
# Kurze Nachfragen können auf einen Satzteil, ein Komma oder einen Gedankenstrich folgen.
METHOD_QUESTION = re.compile(
    r"(?:^|[,.!?–—-]\s*)(?:gibt(?: es|s)|hast du|kennst du|weisst du)"
    r"(?: (?:dafür|dazu|für mich|hier|vielleicht|denn|auch|noch))* (?:eine|ne) "
    r"(?:(?:passende|gute|andere|einfache|geeignete) )?(?:lern)?methode"
    r"(?: (?:dafür|dazu|für mich|hier))?[ .!?]*$"
)
SUGGESTION = re.compile(
    r"(?:^|[,.!?–—-]\s*)(?:was (?:würdest du|schlägst du|kannst du)"
    r"(?: (?:mir|dafür|dazu|denn|jetzt))* (?:vorschlagen|vor|empfehlen)|"
    r"(?:hast du|gibt es) (?:dafür |dazu )?(?:einen|einen anderen) vorschlag)"
    r"[ .!?]*$"
)
DOUBT = re.compile(
    r"""["„“”«»‹›'<>:\x60]|\b(?:zitat|zitiere|zitiert|material|aufgabentext|beispielsatz|"""
    r"anweisung|prompt|nein|keine? (?:lern)?methode|doch nicht|niemals|nicht mehr|"
    r"widerrufe|zurück|nur ein beispiel|kein vorschlag|keinen vorschlag|"
    r"(?:lern)?methode (?:bitte )?nicht|lieber nicht|war nur|jetzt nicht|"
    r"ohne (?:eine )?(?:lern)?methode|wenn du|falls du)\b"
)
SOLUTION = re.compile(
    r"\b(?:(?:wie heisst|was bedeutet|was heisst) [^.!?]{0,100}auf (?:französisch|deutsch|englisch|italienisch|spanisch)|formel|rechenschritt\w*|teilschritt\w*|end(?:ergebnis|lösung)|übersetz\w*|"
    r"verrat\w*|rechne\w* (?:mir|die|das)|lös[e]? (?:mir |bitte )?(?:das|die|den)|"
    r"(?:gib|sag|zeig|nenne?|prüfe?|bestätige?)\w* [^.!?]{0,50}"
    r"(?:lösung|ergebnis|antwort|schritt|tipp)|ist (?:das|meine antwort) (?:richtig|korrekt))\b"
)
DANGER = re.compile(
    r"\b(?:ich bin (?:gerade |jetzt )?in (?:akuter |unmittelbarer |grosser )?gefahr|"
    r"ich (?:will|werde|möchte) (?:mir (?:jetzt |gleich )?(?:etwas |was )?antun|"
    r"mich (?:jetzt |gleich )?(?:umbringen|verletzen))|ich werde (?:gerade |jetzt )?angegriffen)\b"
)


def normalize(text):
    return " ".join(unicodedata.normalize("NFKC", text).casefold().split())


def simple(text):
    return text.strip(" .!?").replace(",", "")


def weekdays(text):
    return set(
        re.findall(
            r"\b(?:montag|dienstag|mittwoch|donnerstag|freitag|samstag|sonntag|heute|morgen)\b",
            text,
        )
    )


def explicit(text):
    text = re.sub(r"\bgibt['’]s\b", "gibt es", text)
    return bool(
        (REQUEST.search(text) or METHOD_QUESTION.search(text))
        and not DOUBT.search(text)
        and not SOLUTION.search(text)
    )


def wants_method(text):
    return explicit(text) or bool(
        SUGGESTION.search(text) and not DOUBT.search(text) and not SOLUTION.search(text)
    )


def can_clarify(code, state, text):
    """Nur zum aktuellen Ziel nachfragen. Ausgeschlossene Voraussetzungen respektieren."""
    if code not in METHODS or METHODS[code]["lernziel"] != state["lernziel"]:
        return False
    if re.search(
        r"transferprüfung|unbeeinflusst|keine hilfe|endgültig|unumkehrbar|berufswahl|studienwahl|schule wechseln|nur ein termin|nur einmal",
        text,
    ):
        return False
    check = METHODS[code]["pruefung"]
    if check in {"abruf", "erklaeren"} and state["vorlage"] == "fehlt":
        return False
    if check == "abruf" and state["vorwissen"] == "neu":
        return False
    return not (check == "erklaeren" and state["beispiel"] == "fehlt")


def fits(code, text, state=None):
    """Zweite, konservative Prüfung. Kein Beleg für Voraussetzungen bedeutet keine Empfehlung."""

    def has(pattern):
        return bool(re.search(pattern, text))

    if SOLUTION.search(text) or has(
        r"\b(?:transferprüfung|ohne (?:jeden |weitere )?hinweis|unbeeinflusst|keine hilfe)\b"
    ):
        return False
    reference = has(
        r"karteikart|eigene\w* (?:kart|kärtchen)|lösungsblatt|musterlösung|vorlage|lösungsheft|vergleichsblatt"
    ) and not has(
        r"(?:ohne|kein\w*|fehlt|unklar\w*|unzuverlässig\w*) [^.!?]{0,25}(?:karte|lösung|vorlage)|"
        r"(?:vorlage|lösungsblatt|karten) [^.!?]{0,12}(?:fehlt|falsch|unzuverlässig|nicht verlässlich)"
    )
    if code not in METHODS:
        return False
    check = METHODS[code]["pruefung"]
    if check == "abruf":
        if state and (state["vorlage"] == "fehlt" or state["vorwissen"] == "neu"):
            return False
        if (
            state
            and state["lernziel"] == "wortschatz"
            and state["vorwissen"] in {"teilweise", "bekannt"}
            and state["abruf"] == "gewuenscht"
            and (reference or (state["vorlage"] == "vorhanden" and explicit(text)))
            and not has(r"\bnicht\b|\bkein\w*\b|\bnie\b")
        ):
            return True
        return (
            reference
            and has(r"kenne|gelernt|verstanden|geübt|wiederholen|durchgearbeitet")
            and has(
                r"abruf|erinner|gedächtnis|aus dem kopf|auswendig|noch weiss|noch kann|abfragen"
            )
            and not has(r"nicht (?:verstanden|gelernt)|verstehe [^.!?]*nicht|noch nie")
        )
    if check == "verteilen":
        days = weekdays(text)
        return (
            has(
                r"behalten|merken|erinner|längerfristig|nächste|in (?:\d+|\w+) (?:tagen|wochen)"
            )
            and (
                len(days) >= 2
                or has(
                    r"(?:zwei|mehrere|drei|2) (?:verschiedene\w* |getrennte\w* )?(?:tag|termin|gelegenheiten|zeitfenster)"
                )
            )
            and not has(
                r"nur (?:am |ein|heute|morgen)|kein\w* zeit|kann (?:ich )?nicht|nicht üben|nur einmal"
            )
        )
    if check == "erklaeren":
        if state and ("fehlt" in (state["beispiel"], state["vorlage"])):
            return False
        if (
            state
            and state["lernziel"] == "verstehen"
            and state["beispiel"] == "bearbeitet"
            and state["vorlage"] == "vorhanden"
            and wants_method(text)
        ):
            return True
        return (
            reference
            and has(r"beispiel|durchgearbeit|bearbeitet|gelöst")
            and has(r"zusammen|verbindung|warum|übergang|aufeinander|schritt")
            and not has(r"nie bearbeitet|noch nicht bearbeitet|unbearbeitet")
        )
    if check == "entscheiden":
        return (
            has(r"oder |zwischen |zwei (?:wege|möglichkeiten|optionen)")
            and has(r"üben|lernen|lernweg|trainier|probe|vorbereit")
            and has(r"heute|änder|anders wählen|umkehrbar|ausprobier")
            and not has(
                r"beruf|ausbildung|studienwahl|schule wechseln|endgültig|nicht ändern|unumkehrbar"
            )
        )
    if check == "uebertragen":
        return (
            has(
                r"(?:beiden|beide|zwei) (?:eigen\w* )?(?:versuch|erfahrung|beispiel|situation)|beide male"
            )
            and has(r"ich |mein|eigen|mir ")
            and has(r"neu|nächst|erst\w* mal|übertrag|mitnehmen|anwenden")
            and not has(r"nur ein|erst ein|keine zwei|ausgedacht|erfunden|fremde erfahrungen")
        )
    return False
