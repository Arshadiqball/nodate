"""regretlog — store reversed decisions with the evidence that changed them."""
from __future__ import annotations


def reverse_decision(log: list[dict], old: str, new: str, evidence: str) -> dict:
    if not old.strip() or not new.strip():
        raise ValueError("old and new required")
    if old.strip() == new.strip():
        raise ValueError("not a reversal")
    if len(evidence.strip()) < 8:
        raise ValueError("evidence required")
    row = {"old": old.strip(), "new": new.strip(), "evidence": evidence.strip()}
    log.append(row)
    return row
