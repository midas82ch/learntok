"""Verwaltung auf dem Arbeitsplatz. Auf Exoscale läuft ausschliesslich catalog.py."""

import json
import secrets
import socket
import subprocess
import threading
import time
import webbrowser
from ipaddress import IPv4Address
from pathlib import Path

import uvicorn
from starlette.applications import Starlette
from starlette.concurrency import run_in_threadpool
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import FileResponse, JSONResponse, PlainTextResponse
from starlette.routing import Route

HERE = Path(__file__).resolve().parent
WEB = HERE / "web"
SSH_OPTIONS = (
    "ssh",
    "-T",
    "-o",
    "BatchMode=yes",
    "-o",
    "IdentitiesOnly=yes",
    "-o",
    "StrictHostKeyChecking=yes",
    "-o",
    "ConnectTimeout=7",
    "-i",
    str(Path.home() / ".ssh" / "learntok_exoscale"),
)


def backend(data):
    # JSON wird nur über die Standardeingabe übertragen. Der SSH-Befehl ist fest.
    try:
        host = IPv4Address((HERE / "exoscale.host").read_text(encoding="utf-8-sig").strip())
        command = (
            *SSH_OPTIONS,
            f"ubuntu@{host}",
            (
                "sudo -n -u learntok-katalog /usr/bin/python3 -I -B "
                "/usr/local/lib/learntok/katalog/catalog.py verwaltung"
            ),
        )
        result = subprocess.run(
            command,
            input=json.dumps(data).encode(),
            capture_output=True,
            timeout=16,
            check=False,
        )
        if result.returncode:
            return {40: 400, 43: 403, 49: 409}.get(result.returncode, 503), None
        return 200, json.loads(result.stdout)
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return 503, None


def create_app(port, token, execute):
    host = f"127.0.0.1:{port}"
    origin = "http://" + host
    started = time.monotonic()

    async def page(request):
        return FileResponse(WEB / (request.url.path[1:] or "index.html"))

    async def api(request):
        auth = request.headers.get("authorization", "").encode()
        if time.monotonic() - started > 3600 or not secrets.compare_digest(
            auth, ("Bearer " + token).encode()
        ):
            return JSONResponse(None, status_code=403)
        action = {"lesen": True}
        if request.method == "POST":
            if request.headers.get("origin") != origin:
                return JSONResponse(None, status_code=403)
            if request.headers.get("content-type") != "application/json":
                return JSONResponse(None, status_code=415)
            raw = bytearray()
            async for part in request.stream():
                if len(raw) + len(part) > 2048:
                    return JSONResponse(None, status_code=413)
                raw.extend(part)
            try:
                payload = json.loads(raw)
            except (ValueError, RecursionError):
                return JSONResponse(None, status_code=400)
            if not isinstance(payload, dict):
                return JSONResponse(None, status_code=400)
            action = {"entscheiden": payload}
        status, body = await run_in_threadpool(execute, action)
        return JSONResponse(body, status_code=status)

    app = Starlette(
        routes=[
            Route("/", page),
            Route("/buch.svg", page),
            Route("/stil.css", page),
            Route("/verwaltung.js", page),
            Route("/api/katalog", api, methods=["GET", "POST"]),
        ]
    )

    async def guard(request, call_next):
        if (
            request.headers.get("host") != host
            or request.headers.get("origin", origin) != origin
        ):
            return PlainTextResponse("Zugriff verweigert", status_code=403)
        response = await call_next(request)
        response.headers.update(
            {
                "Cache-Control": "no-store",
                "Referrer-Policy": "no-referrer",
                "X-Content-Type-Options": "nosniff",
                "Content-Security-Policy": "default-src 'self'; frame-ancestors 'none'; object-src 'none'; base-uri 'none'; form-action 'none'",
            }
        )
        return response

    app.add_middleware(BaseHTTPMiddleware, dispatch=guard)
    return app


def main():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        sock.listen(16)
        port = sock.getsockname()[1]
        token = secrets.token_urlsafe(32)
        app = create_app(port, token, backend)
        config = uvicorn.Config(
            app,
            access_log=False,
            log_level="error",
            proxy_headers=False,
            ws="none",
            lifespan="off",
        )
        print("LearnTok öffnet die Verwaltung im Browser. Mit Strg+C schliessen.")
        threading.Timer(
            0.5, webbrowser.open, args=(f"http://127.0.0.1:{port}/#{token}",)
        ).start()
        uvicorn.Server(config).run(sockets=[sock])


if __name__ == "__main__":
    main()
