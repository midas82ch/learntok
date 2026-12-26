"""Nur für lokale UI-Prüfungen. Die Datenbank wird beim Beenden verworfen."""

import tempfile
from pathlib import Path

import uvicorn

from katalog import catalog
from katalog.verwaltung import create_app
from tests.test_katalog import sandbox, seed

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp) / "fiktiv.sqlite"
        catalog.install(path, seed())
        app = create_app(18731, "fiktiv", sandbox(path))
        uvicorn.run(app, host="127.0.0.1", port=18731, access_log=False)
