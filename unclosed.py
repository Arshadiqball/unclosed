"""A job file is kept only after the loopbook reaches its lesson."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['loopbook']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import loopbook

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, close):
    book = loopbook.LoopBook()
    book.open_job("lease", "read the date", ["lease"])
    book.advance("lease")
    book.advance("lease")
    if close:
        book.advance("lease", "pytest -q")
        book.advance("lease", "March is the date")
    job = book.jobs["lease"]
    if job["state"] != "lesson":
        return _refuse(job["state"])
    return _keep(directory, job["lesson"])
