#!/usr/bin/env python3
"""Compute a CS paper pre-submission audit score from JSON.

Input JSON may be either:
{
  "problem_importance": 8,
  "research_gap": 7,
  ...
}

or:
{
  "scores": {"problem_importance": 8, ...},
  "notes": {"problem_importance": "..."}
}
"""

from __future__ import annotations

import json
import sys
from pathlib import Path


RUBRIC = {
    "problem_importance": ("Problem importance", 10),
    "research_gap": ("Research gap", 10),
    "method_clarity": ("Method clarity", 15),
    "theoretical_rigor": ("Theoretical rigor", 10),
    "experimental_design": ("Experimental design", 15),
    "result_analysis": ("Result analysis", 10),
    "writing_storyline": ("Writing storyline", 10),
    "submission_friendliness": ("Submission friendliness", 10),
    "format_compliance": ("Format compliance", 5),
    "low_level_errors": ("Low-level errors", 5),
}


def band(total: float) -> str:
    if total >= 90:
        return "Ready to submit"
    if total >= 80:
        return "Minor revision before submission"
    if total >= 70:
        return "Targeted revision required"
    if total >= 60:
        return "Major reviewer risk"
    return "Not ready"


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: score_audit.py scores.json", file=sys.stderr)
        return 2

    data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    scores = data.get("scores", data)
    notes = data.get("notes", {})

    total = 0.0
    rows = []
    errors = []

    for key, (label, max_points) in RUBRIC.items():
        raw = scores.get(key, 0)
        try:
            value = float(raw)
        except (TypeError, ValueError):
            errors.append(f"{key}: score is not numeric: {raw!r}")
            value = 0.0
        if value < 0 or value > max_points:
            errors.append(f"{key}: score {value:g} outside 0-{max_points}")
        value = max(0.0, min(value, float(max_points)))
        total += value
        rows.append((label, value, max_points, notes.get(key, "")))

    result = {
        "total": round(total, 1),
        "max_total": 100,
        "band": band(total),
        "scores": [
            {
                "dimension": label,
                "score": value,
                "max": max_points,
                "note": note,
            }
            for label, value, max_points, note in rows
        ],
        "errors": errors,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
