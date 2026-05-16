from __future__ import annotations

from collections import Counter
from typing import Iterable


FAILURE_KEYWORDS = {
    "coordinate_shift": ["offset", "wrong coordinate", "missed button", "coordinate"],
    "repeat_action": ["repeat", "loop", "stuck"],
    "wrong_input": ["wrong input", "typing error", "text error"],
    "premature_complete": ["early complete", "premature", "not finished"],
}


def analyze_failures(records: Iterable[str]) -> dict[str, int]:
    """Count common GUI Agent failure patterns from textual records."""
    counter: Counter[str] = Counter()
    for record in records:
        lower = record.lower()
        matched = False
        for category, keywords in FAILURE_KEYWORDS.items():
            if any(keyword in lower for keyword in keywords):
                counter[category] += 1
                matched = True
        if not matched:
            counter["other"] += 1
    return dict(counter)
