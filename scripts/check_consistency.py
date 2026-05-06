#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml


PLACEHOLDER_PATTERNS = [
    r"\[Pending\]",
    r"\[To be completed\]",
    r"\[Insert [^\]]+\]",
]


def word_count(text: str) -> int:
    return len(re.findall(r"\b\S+\b", text))


def main() -> None:
    parser = argparse.ArgumentParser(description="Run lightweight manuscript consistency checks.")
    parser.add_argument("manuscript", help="Path to manuscript markdown")
    parser.add_argument("--journal-profile", help="Path to journal YAML profile")
    args = parser.parse_args()

    manuscript = Path(args.manuscript)
    text = manuscript.read_text(encoding="utf-8")
    failures: list[str] = []

    if "## Abstract" in text and "## 1. Introduction" in text:
        abstract = text.split("## Abstract", 1)[1].split("## 1. Introduction", 1)[0]
        if args.journal_profile:
            profile = yaml.safe_load(Path(args.journal_profile).read_text(encoding="utf-8"))
            limit = profile["journal"].get("abstract_word_limit")
            if limit is not None and word_count(abstract) > limit:
                failures.append(f"Abstract exceeds journal limit: {word_count(abstract)} > {limit}")

    figure_section = text.split("## Figures", 1)[1] if "## Figures" in text else ""
    for relative_path in re.findall(r"`([^`]+\.(?:png|jpg|jpeg|pdf))`", figure_section):
        candidate = manuscript.parent.parent / relative_path
        if not candidate.exists():
            failures.append(f"Missing figure asset: {relative_path}")

    for pattern in PLACEHOLDER_PATTERNS:
        if re.search(pattern, text):
            failures.append(f"Placeholder remains in manuscript matching pattern: {pattern}")

    if failures:
        print("CONSISTENCY CHECK FAILED")
        for item in failures:
            print(f"- {item}")
        sys.exit(1)

    print("OK: manuscript passed lightweight consistency checks")


if __name__ == "__main__":
    main()
