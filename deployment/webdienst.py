"""Start des geschützten, lokalen LearnTok-Webdienstes."""

import sys
from pathlib import Path

import uvicorn

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from pilot.app import create_app

    uvicorn.run(
        create_app(),
        host="127.0.0.1",
        port=18276,
        proxy_headers=False,
        server_header=False,
        access_log=False,
        log_level="critical",
        ws="none",
        limit_concurrency=24,
    )
