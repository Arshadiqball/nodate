"""A reversal is kept only when the evidence contains a digit."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['regretlog']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import regretlog

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, evidence):
    log = []
    row = regretlog.reverse_decision(log, "June", "March", evidence)
    if not any(char.isdigit() for char in row["evidence"]):
        return _refuse("no date")
    return _keep(directory, row["new"])
