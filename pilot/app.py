"""Ein Prozess, je ein flüchtiger Dialog pro autorisiertem Browser. Keine Chatprotokolle."""

import asyncio
import json
import os
import secrets
import sqlite3
import time
from collections import deque
from pathlib import Path

from starlette.applications import Starlette
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse, PlainTextResponse, Response
from starlette.routing import Route

from deployment.check_openai import CheckError, unique_object
from dialog import freigaben, modell
from dialog.freitext import Draft
from dialog.limit import LIMIT
from dialog.steuerung import Session, Turn, render

from . import codezugang as accounts

HOST = "learntok.ma-pi.ch"
LOCAL = "127.0.0.1:18276"
ORIGINS = {HOST: "https://" + HOST, LOCAL: "http://" + LOCAL}
ASSETS = {
    "/": "index.html",
    "/stil.css": "stil.css",
    "/lernen.js": "lernen.js",
    "/buch.svg": "buch.svg",
}
WEB = Path(__file__).parent / "web"


class Access:
    def __init__(self, nr, remaining, reader, path):
        self.nr = nr
        self.path = path
        self.limit = LIMIT
        self.session = Session(reader)
        self.remaining = remaining
        self.expires = time.monotonic() + 3600
        self.lock = asyncio.Lock()

    def refresh(self):
        n = accounts.remaining(self.nr, self.path)
        if n is None:
            return False
        self.remaining = min(n, self.limit)
        return True

    def spend(self):
        if not self.remaining:
            return False
        n = accounts.charge(self.nr, self.path)
        if n is None:
            self.remaining = 0
            return False
        self.limit -= 1
        self.remaining = min(n, self.limit)
        return True

    def answer(self, action):
        return JSONResponse({**render(action, self.session.contextual), "rest": self.remaining})


def deny(status=403):
    return JSONResponse({"fehler": "Kein gültiger Zugang."}, status_code=status)


def create_app(codefile=accounts.FILE, reader=freigaben.read, *, secret=None):
    if secret is None:
        secret = (Path(os.environ["CREDENTIALS_DIRECTORY"]) / "pilot_schluessel").read_bytes()
    if not isinstance(secret, bytes) or len(secret) != 32:
        raise RuntimeError("Zugang nicht eingerichtet")
    accounts.install(codefile, secret=secret)
    sign_in = asyncio.Lock()
    failures = deque(maxlen=90)
    sessions = {}
    key = modell.credential()
    provider = asyncio.Lock()

    async def page(request):
        name = ASSETS[request.url.path]
        mime = {
            ".html": "text/html",
            ".css": "text/css",
            ".js": "text/javascript",
            ".svg": "image/svg+xml",
        }
        path = WEB / name
        return Response(path.read_bytes(), media_type=mime[path.suffix])

    async def authenticate(request, data):
        registration = set(data) == {"einladung", "code", "wiederholung"}
        if not registration and set(data) != {"code"}:
            return deny(400)
        # Nur vom lokalen Proxy gesetzte Adresse verwenden, kurzzeitig nur als Hash.
        address = request.headers.get("x-forwarded-for", "").split(",")[-1].strip()
        source = hash(address)
        async with sign_in:
            now = time.monotonic()
            while failures and failures[0][0] <= now - 60:
                failures.popleft()
            if (
                len(sessions) >= 16
                or len(failures) >= 90
                or sum(i == source for _, i in failures) >= 12
            ):
                return deny(429)
            try:
                if registration:
                    result = await asyncio.to_thread(
                        accounts.register,
                        data["einladung"],
                        data["code"],
                        data["wiederholung"],
                        secret,
                        codefile,
                    )
                else:
                    result = await asyncio.to_thread(
                        accounts.login, data["code"], secret, codefile
                    )
                if result:
                    nr, n = result
                    sid = secrets.token_urlsafe(32)
                    sessions[sid] = Access(nr, n, reader, codefile)
                    return JSONResponse({"zugang": sid, "rest": n})
                status = 403
            except accounts.InviteInvalid:
                status = 410
            except accounts.CodeUsed:
                status = 409
            except accounts.CodeInvalid:
                status = 422 if registration else 403
            failures.append((time.monotonic(), source))
            return deny(status)

    async def api(request):
        if request.headers.get("origin") != ORIGINS[request.headers["host"]]:
            return deny()
        if request.headers.get("content-type") != "application/json":
            return deny(415)
        raw = bytearray()
        async for part in request.stream():
            if len(raw) + len(part) > 8192:
                return deny(413)
            raw.extend(part)
        try:
            data = json.loads(raw, object_pairs_hook=unique_object)
        except (ValueError, RecursionError, CheckError):
            return deny(400)
        if not isinstance(data, dict):
            return deny(400)
        now = time.monotonic()
        for sid in list(sessions):
            if sessions[sid].expires <= now:
                sessions.pop(sid).session.interrupt("beenden")
        if request.url.path == "/api/zugang":
            return await authenticate(request, data)
        if len(data) != 1:
            return deny(400)
        auth = request.headers.get("authorization", "")
        sid = auth.removeprefix("Bearer ")
        access = sessions.get(sid)
        if access is None or not auth.startswith("Bearer "):
            return deny()
        session = access.session
        try:
            async with access.lock:
                if session.closed or not access.refresh():
                    sessions.pop(sid, None)
                    return deny()
                if "befehl" in data:
                    command = data["befehl"]
                    if command not in (
                        "verwerfen",
                        "pause",
                        "fortsetzen",
                        "abbrechen",
                        "beenden",
                    ):
                        return deny(400)
                    action = session.interrupt(command)
                    if session.closed:
                        sessions.pop(sid, None)
                    return access.answer(action)
                if "text" not in data or type(data["text"]) is not str:
                    return deny(400)
                turn = await asyncio.to_thread(session.begin, data["text"])
                if not isinstance(turn, Turn):
                    return access.answer(turn)
                if not key or provider.locked() or not access.spend():
                    session.interrupt("verwerfen")
                    return access.answer("besetzt" if provider.locked() else "ausfall")
            # Keine Sitzungsverriegelung während des Modellaufrufs. Abbruch bleibt möglich.
            async with provider:
                proposal, _ = await asyncio.to_thread(modell.request, turn, key)
                if isinstance(proposal, Draft):
                    async with access.lock:
                        if (
                            access.expires <= time.monotonic()
                            or session.closed
                            or not access.refresh()
                        ):
                            return deny()
                        if session.pending is not turn:
                            return deny(409)
                        if not access.spend():
                            proposal = "kontingent"
                    if isinstance(proposal, Draft):
                        proposal, _ = await asyncio.to_thread(
                            modell.request, turn, key, proposal
                        )
            async with access.lock:
                if access.expires <= time.monotonic() or session.closed or not access.refresh():
                    return deny()
                action = await asyncio.to_thread(session.finish, turn, proposal)
                if action is None:
                    return deny(409)
                return access.answer(action)
        except sqlite3.Error:
            session.interrupt("verwerfen")
            return deny(503)
        except (ValueError, OSError, TypeError, KeyError, RuntimeError):
            session.interrupt("verwerfen")
            return access.answer("gesperrt")

    async def guard(request, call_next):
        host = request.headers.get("host", "")
        if host not in ORIGINS or request.url.query:
            return deny()
        try:
            response = await call_next(request)
        except (sqlite3.Error, OSError):
            response = deny(503)
        if response.status_code in (404, 405):
            response = PlainTextResponse(
                "Seite nicht verfügbar.", status_code=response.status_code
            )
        response.headers.update(
            {
                "Cache-Control": "no-store",
                "Content-Security-Policy": "default-src 'self'; frame-ancestors 'none'; base-uri 'none'; object-src 'none'; form-action 'none'",
                "Referrer-Policy": "no-referrer",
                "X-Content-Type-Options": "nosniff",
                "X-Robots-Tag": "noindex, nofollow",
                "Permissions-Policy": "camera=(), microphone=(), geolocation=()",
                "X-LearnTok": "pilot",
            }
        )
        return response

    app = Starlette(
        routes=[
            *(Route(path, page) for path in ASSETS),
            Route("/api/zugang", api, methods=["POST"]),
            Route("/api/dialog", api, methods=["POST"]),
        ]
    )
    app.add_middleware(BaseHTTPMiddleware, dispatch=guard)
    return app
