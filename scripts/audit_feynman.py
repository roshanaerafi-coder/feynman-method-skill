#!/usr/bin/env python3
"""Lightweight rubric linter for Feynman Method responses and transcripts."""

import argparse
import json
import sys
from pathlib import Path

JARGON_TERMS = [
    "segmentation",
    "ground truth",
    "sota",
    "end-to-end",
    "latent",
    "hyperparameter",
    "multimodal",
]


def audit_text(text: str) -> dict:
    lowered = text.lower()
    found_jargon = [term for term in JARGON_TERMS if term in lowered]
    has_analogy_cue = any(k in lowered for k in ["like ", "analogy", "imagine ", "similar to"])
    has_gap_cue = any(k in lowered for k in ["gap", "missing", "assume", "unclear", "error"])
    has_question = "?" in text

    checks = {
        "no_unexplained_jargon": len(found_jargon) == 0,
        "includes_analogy_or_comparison": has_analogy_cue,
        "surfaces_gap_or_assumption": has_gap_cue,
        "ends_with_recall_question": has_question,
    }
    return {
        "passed": all(checks.values()),
        "checks": checks,
        "flagged_jargon": found_jargon,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit Feynman skill output.")
    parser.add_argument("file", type=Path, help="Path to a transcript or draft response")
    args = parser.parse_args()

    if not args.file.exists():
        print(f"File not found: {args.file}", file=sys.stderr)
        return 2

    content = args.file.read_text(encoding="utf-8")
    result = audit_text(content)
    print(json.dumps(result, indent=2))
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
