#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


CITATION_RE = re.compile(r"\[(\d+(?:[–-]\d+)?(?:,\s*\d+(?:[–-]\d+)?)*)\]")
REF_RE = re.compile(r"^(\d+)\.\s")


def expand_citation(block: str) -> list[int]:
    values: list[int] = []
    for part in re.split(r",\s*", block):
        if "–" in part:
            start, end = part.split("–")
            values.extend(range(int(start), int(end) + 1))
        elif "-" in part:
            start, end = part.split("-")
            values.extend(range(int(start), int(end) + 1))
        else:
            values.append(int(part))
    return values


def main() -> None:
    parser = argparse.ArgumentParser(description="Check numeric reference order in a manuscript markdown file.")
    parser.add_argument("manuscript", help="Path to manuscript markdown")
    args = parser.parse_args()

    text = Path(args.manuscript).read_text(encoding="utf-8")
    if "## References" not in text:
        print("ERROR: manuscript has no '## References' section")
        sys.exit(1)

    body, remainder = text.split("## References", 1)
    refs_block = remainder.split("## Figures", 1)[0]
    reference_numbers = [int(m.group(1)) for line in refs_block.splitlines() if (m := REF_RE.match(line))]

    first_seen: list[int] = []
    for match in CITATION_RE.finditer(body):
        for value in expand_citation(match.group(1)):
            if value not in first_seen:
                first_seen.append(value)

    expected = list(range(1, len(reference_numbers) + 1))
    ok = True
    if reference_numbers != expected:
        print(f"FAIL: reference list numbering is not sequential: {reference_numbers[:10]} ...")
        ok = False
    if first_seen != expected:
        print(f"FAIL: first appearance order is {first_seen[:15]} ... expected {expected[:15]} ...")
        ok = False
    if sorted(set(first_seen)) != reference_numbers:
        print("FAIL: cited references and reference list entries do not match exactly")
        ok = False

    if not ok:
        sys.exit(1)

    print("OK: reference numbering matches first appearance order")


if __name__ == "__main__":
    main()
