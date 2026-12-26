"""Geschützte, durch die Projektleitung gestartete Textschnittstelle. Nur fiktive Fälle."""

import json
import sys
import threading

from deployment.check_openai import CheckError, unique_object

from . import freigaben, modell
from .freitext import Draft
from .limit import valid_limit
from .steuerung import Session, Turn, render

COMMANDS = {"pause", "fortsetzen", "verwerfen", "beenden", "abbrechen"}


class Service:
    def __init__(self, send):
        self.session = Session(freigaben.read)
        self.lock = threading.Lock()
        self.send = send
        self.key = None
        self.remaining = None
        self.busy = False

    def emit(self, code, **audit):
        # Unter derselben Sperre wie Freigabeprüfung, Unterbrechung und Sitzungsende.
        self.send({**render(code, self.session.contextual), "rest": self.remaining, **audit})

    def complete(self, turn):
        try:
            proposal, audit = modell.request(turn, self.key)
            if isinstance(proposal, Draft):
                with self.lock:
                    if self.session.pending is not turn or not self.remaining:
                        proposal = "kontingent"
                    else:
                        self.remaining -= 1
                if isinstance(proposal, Draft):
                    proposal, audit = modell.request(turn, self.key, proposal, audit)
        except (ValueError, KeyError, TypeError, OSError, RuntimeError):
            # Keine fremden Fehlermeldungen oder Inhalte an Konsole oder Journal.
            proposal, audit = None, {}
        with self.lock:
            self.busy = False
            try:
                code = self.session.finish(turn, proposal)
            except (OSError, ValueError, TypeError, KeyError, RuntimeError):
                self.session.interrupt("verwerfen")
                code = "gesperrt"
            if code is not None:
                self.emit(code, **audit)

    def handle(self, line):
        with self.lock:
            if self.session.closed:
                return
            try:
                data = json.loads(line, object_pairs_hook=unique_object)
                if type(data) is not dict or len(data) != 1:
                    raise ValueError
                command = data.get("befehl")
                if type(command) is str and command in COMMANDS:
                    self.emit(self.session.interrupt(command))
                    return
                if "fiktive_aufrufe" in data and self.remaining is None:
                    n = data["fiktive_aufrufe"]
                    if not valid_limit(n):
                        raise ValueError
                    self.remaining = n
                    self.key = modell.credential()
                    self.emit("weiter" if self.key else "ausfall")
                    return
                if "text" not in data or self.remaining is None:
                    raise ValueError
                result = self.session.begin(data["text"])
                if not isinstance(result, Turn):
                    self.emit(result)
                    return
                if self.busy or not self.key or not self.remaining:
                    self.session.interrupt("verwerfen")
                    self.emit("besetzt" if self.busy else "ausfall")
                    return
                self.remaining -= 1
                self.busy = True
                threading.Thread(target=self.complete, args=(result,), daemon=True).start()
            except (CheckError, ValueError, TypeError, RecursionError):
                self.session.interrupt("verwerfen")
                self.emit("gesperrt")
            except (OSError, KeyError, RuntimeError):
                self.session.interrupt("verwerfen")
                self.emit("ausfall")


def main():
    def write(response):
        print(json.dumps(response), flush=True)

    service = Service(write)
    while not service.session.closed:
        line = sys.stdin.buffer.readline(16385)
        if not line or len(line) > 16384 or not line.endswith(b"\n"):
            with service.lock:
                service.session.interrupt("abbrechen")
            break
        service.handle(line)
