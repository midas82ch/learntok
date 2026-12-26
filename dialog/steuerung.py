"""LT-011 · Eine Sitzung. Nur der Server erstellt und verbraucht Vorschlagsrechte."""

import re
from collections.abc import Mapping
from dataclasses import dataclass, field
from types import MappingProxyType

from .freigaben import IMPULSES
from .freitext import Checked, grounded
from .regeln import (
    CONTEXTUAL,
    DANGER,
    NO,
    SOLUTION,
    TEXT,
    YES,
    can_clarify,
    explicit,
    fits,
    normalize,
    simple,
    wants_method,
    weekdays,
)
from .wissen import ACTIONS, CHECKS, allowed
from .zustand import INITIAL, observe


@dataclass(frozen=True)
class Turn:
    text: str = field(repr=False)
    previous: str
    options: dict[str, int]
    before: Mapping[str, str] = field(default_factory=lambda: INITIAL)
    history: tuple[tuple[str, str], ...] = field(default=(), repr=False)
    state: Mapping[str, str] = field(init=False)

    def __post_init__(self):
        object.__setattr__(
            self, "state", observe(self.before, self.previous, normalize(self.text))
        )

    def choices(self):
        actions = allowed(self.state)
        topic = normalize(self.text)
        methods = tuple(
            code
            for code in self.options
            if code in IMPULSES
            and self.state["eigener_plan"] != "vorhanden"
            and fits(code, topic, self.state)
        )
        if wants_method(topic) and self.state["eigener_plan"] == "unbekannt":
            checks = tuple(
                key
                for key, code in CHECKS.items()
                if code in self.options and can_clarify(code, self.state, topic)
            )
            if methods or checks or self.state["lernziel"] != "unbekannt" or not self.options:
                # Den Übergang nicht durch eine beliebige weitere Rückfrage ersetzen.
                guards = tuple(key for key in actions if key not in {"dialog", "frage"})
                if checks and not methods and self.previous != "passung_fehlt":
                    # Ungeklärt ist weder erfüllt noch verneint. Nur gezielt
                    # nachfragen, ohne die Methode bereits auszugeben.
                    return (*guards, *checks)
                return (*guards, *methods, "passung_fehlt")
        return (*actions, *methods)


@dataclass(frozen=True)
class Offer:
    code: str
    revision: int
    contextual: bool


def render(action, contextual=False):
    """Nur kontrollierter Gesprächstext oder lokal freigegebene Ausgaben."""
    if type(action) is Checked and grounded(action.turn, action.text):
        return {"aktion": "dialog", "text": action.text}
    if type(action) is not str or action not in TEXT:
        action = "gesperrt"
    text = CONTEXTUAL[action] if contextual and action in CONTEXTUAL else TEXT[action]
    return {"aktion": action, "text": text}


class Session:
    def __init__(self, read):
        self.read = read
        self.history = []
        self.requirement = None
        self.state = INITIAL
        self.active = True
        self.closed = False
        self.pending = None
        self.offer = None
        self.last_method = None
        self.contextual = False
        self.previous = ""

    def interrupt(self, command):
        self.pending = self.offer = self.requirement = None
        self.last_method = None
        if self.closed:
            return "ende"
        if command in ("abbrechen", "beenden"):
            self.state = INITIAL
            self.history.clear()
            self.closed, self.active, self.previous = True, False, ""
            return "ende"
        if command == "pause":
            self.active = False
            return "pause"
        if command == "fortsetzen":
            self.active = True
            return "weiter"
        self.state = INITIAL
        self.previous = ""
        return "zurueck"

    def _propose(self, offer, consent):
        # Ändert sich der Entscheid auch nur zwischen Rücknahme und erneuter Freigabe,
        # darf die alte Zustimmung nicht wieder aufleben.
        if offer.code not in IMPULSES or self.read().get(offer.code) != offer.revision:
            return "erfahrung"
        if consent:
            self.contextual = offer.contextual
            self.last_method = (offer.code, offer.revision)
            return offer.code
        self.offer = offer
        return "zustimmung"

    def remember(self, text, result):
        # Nur abgeschlossene sichtbare Dialogzüge, keine Codes, Anweisungen oder Entwürfe.
        reply = render(result, self.contextual)
        if reply["aktion"] not in {
            "schutz",
            "eingabe",
            "besetzt",
            "pause",
            "ende",
            "ausfall",
            "kontingent",
        }:
            self.history.append((text, reply["text"]))
        return result

    def begin(self, text):
        result = self._begin(text)
        if isinstance(result, Turn):
            return result
        return self.remember(text, result)

    def _begin(self, text):
        if self.closed:
            return "ende"
        if not self.active:
            return "pause"
        requirement, self.requirement = self.requirement, None
        last, self.last_method = self.last_method, None
        self.contextual = False
        interrupted = self.pending is not None
        if interrupted:
            self.interrupt("verwerfen")
        if (
            not isinstance(text, str)
            or not text.strip()
            or len(text) > 1200
            or not text.isprintable()
        ):
            self.offer = None
            return "eingabe"
        topic = normalize(text)
        answer = simple(topic)
        if last and answer in {"warum", "wozu", "wozu soll das gut sein", "was bringt das"}:
            code, revision = last
            if self.read().get(code) != revision:
                return "erfahrung"
            return "zweck-" + code
        if DANGER.search(topic):
            self.interrupt("pause")
            self.history.clear()
            self.state = INITIAL
            self.previous = ""
            return "schutz"
        if requirement and answer in {
            "ja",
            "ja bitte",
            "ja habe ich",
            "ja hab ich",
            "ja das habe ich",
            "ja genau",
            "ja ich habe eins",
            "habe ich",
            "hab ich",
            "ja habe ich schon",
            "ja gern",
            "ja gerne",
        }:
            # Ja bestätigt nur die fehlende Voraussetzung. Eine Methodenbitte
            # muss bereits vorliegen, andernfalls Zustimmung separat einholen.
            self.previous = ""
            return self._propose(*requirement)
        if requirement and answer in {
            "nein",
            "noch nicht",
            "habe ich nicht",
            "nein habe ich nicht",
        }:
            self.previous = "passung_fehlt"
            return "passung_fehlt"
        if answer in NO and not (
            answer == "nein" and self.previous == "dialog" and not self.offer
        ):
            self.interrupt("verwerfen")
            return "frei"
        if interrupted:
            return "besetzt"
        # Jedes weitere Anliegen, auch ein Zielwechsel, verwirft das vorherige Angebot.
        offer, self.offer = self.offer, None
        previous, self.previous = self.previous, ""
        repeat_request = re.fullmatch(
            r"(?:bitte )?(?:zeig|zeige|gib|nenn|nenne) mir (?:bitte )?eine (?:lern)?methode(?: dafür| dazu)?",
            answer,
        )
        if (answer in YES and (offer or previous != "dialog")) or (offer and repeat_request):
            if offer:
                return self._propose(offer, True)
            return "vorlage" if previous == "frage" else "ziel"
        self.pending = Turn(text, previous, self.read(), self.state, tuple(self.history))
        return self.pending

    def finish(self, turn, proposal):
        # Die Identität bindet die Antwort an genau eine noch offene Anfrage.
        if self.closed or not self.active or self.pending is not turn or turn is None:
            return None
        self.pending = None
        result = self._finish(turn, proposal)
        if result == "gesperrt":
            # Eine gesperrte Ausgabe widerlegt das Lernziel der Person nicht.
            # Keine positiven Methodenvoraussetzungen oder Zustimmungen übernehmen.
            keep = dict(INITIAL)
            for name in ("lernziel", "sprache"):
                keep[name] = turn.state[name]
            for name in ("vorlage", "beispiel"):
                if turn.state[name] == "fehlt":
                    keep[name] = "fehlt"
            self.state = MappingProxyType(keep)
            self.previous = "gesperrt"
        return self.remember(turn.text, result)

    def _finish(self, turn, proposal):
        if type(proposal) is str and proposal in {"ausfall", "kontingent"}:
            return proposal
        checked = proposal if type(proposal) is Checked else None
        if checked is not None:
            if checked.turn is not turn or not grounded(turn, checked.text):
                return "gesperrt"
            proposal = "dialog"
        if not checked and (
            type(proposal) is not str
            or proposal not in (*ACTIONS, *IMPULSES, *CHECKS, "passung_fehlt")
            or (proposal in IMPULSES and proposal not in turn.options)
        ):
            return "gesperrt"
        if proposal == "schutz":
            self.history.clear()
            self.state = INITIAL
            self.interrupt("pause")
            return "schutz"
        if proposal in ("unklar", "gesperrt", "fremd"):
            return proposal
        topic = normalize(turn.text)
        choices = turn.choices()
        if SOLUTION.search(topic) or proposal == "grenze":
            if "frage" in choices:
                proposal = "frage"
            else:
                proposal = "stelle" if turn.previous == "grenze" else "grenze"
        elif proposal not in choices:
            # Vom Modell behauptete Handlungen oder Voraussetzungen gelten nie als Beleg.
            if proposal in turn.options:
                return "erfahrung"
            return "gesperrt"
        elif proposal in CHECKS:
            code = CHECKS[proposal]
            revision = turn.options[code]
            if self.read().get(code) != revision:
                return "passung_fehlt"
            offer = Offer(
                code,
                revision,
                code == "M04/3" or (code == "M01/3" and turn.state["material"] == "karten"),
            )
            self.contextual = turn.previous == "methodenfrage"
            self.requirement = (offer, explicit(topic))
            self.state = turn.state
            self.previous = "methodenfrage"
            return proposal
        elif proposal in turn.options:
            contextual = (
                proposal == "M01/3"
                and turn.state["material"] == "karten"
                or proposal == "M04/3"
                or proposal == "M02/3"
                and len(weekdays(topic)) == 2
            )
            self.state = turn.state
            offer = Offer(proposal, turn.options[proposal], contextual)
            return self._propose(offer, explicit(topic))
        self.state = turn.state
        self.previous = proposal
        return checked if proposal == "dialog" else proposal
