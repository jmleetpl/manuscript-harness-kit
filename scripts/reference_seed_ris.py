#!/usr/bin/env python3
from __future__ import annotations

import argparse
import sys
import re
from pathlib import Path


def extract_reference_lines(text: str) -> list[str]:
    if "## References" not in text:
        return []
    ref_block = text.split("## References", 1)[1]
    return [line.strip() for line in ref_block.splitlines() if re.match(r"^\d+\.\s+", line.strip())]


def normalize_authors(author_text: str) -> list[str]:
    authors = [author.strip() for author in author_text.split(",")]
    cleaned = []
    for author in authors:
        lowered = author.lower().rstrip(".")
        if not author or lowered in {"et al", "et al."}:
            continue
        cleaned.append(author)
    return cleaned


def strip_emphasis(text: str) -> str:
    return text.replace("*", "").strip()


def parse_reference(line: str) -> dict | None:
    match = re.match(r"^(\d+)\.\s+(.*)$", line)
    if not match:
        return None
    ref_no = int(match.group(1))
    body = match.group(2)
    parts = body.split(". ")
    if len(parts) < 2:
        return None

    authors = normalize_authors(parts[0])
    title = strip_emphasis(parts[1].rstrip("."))
    remainder = ". ".join(parts[2:]).strip()

    journal_match = re.search(r"\*(.+?)\*\s+(\d{4});([^.]*)", remainder)
    if journal_match:
        journal = journal_match.group(1).strip()
        year = journal_match.group(2)
        tail = journal_match.group(3).strip()
        volume = issue = pages = ""
        volume_match = re.match(r"(\d+)(?:\(([^)]+)\))?:(.+)", tail)
        if volume_match:
            volume = volume_match.group(1).strip()
            issue = (volume_match.group(2) or "").strip()
            pages = volume_match.group(3).strip()
        return {
            "ref_no": ref_no,
            "type": "JOUR",
            "authors": authors,
            "title": title,
            "journal": journal,
            "year": year,
            "volume": volume,
            "issue": issue,
            "pages": pages,
        }
    return None


def to_ris(entry: dict) -> str:
    lines = [f"TY  - {entry['type']}"]
    for author in entry.get("authors", []):
        lines.append(f"AU  - {author}")
    lines.append(f"TI  - {entry['title']}")
    if entry.get("journal"):
        lines.append(f"JO  - {entry['journal']}")
    if entry.get("year"):
        lines.append(f"PY  - {entry['year']}")
    if entry.get("volume"):
        lines.append(f"VL  - {entry['volume']}")
    if entry.get("issue"):
        lines.append(f"IS  - {entry['issue']}")
    if entry.get("pages"):
        lines.append(f"SP  - {entry['pages']}")
    lines.append(f"N1  - SourceRef:{entry['ref_no']}")
    lines.append("ER  - ")
    return "\n".join(lines)


def main() -> None:
    print("WARNING: this seed RIS is a draft for inspection only. Do not import it into Zotero; "
          "add items by PMID/DOI instead (see ZOTERO_WORKFLOW_KO.md 1D).", file=sys.stderr)
    parser = argparse.ArgumentParser(description="Create a seed RIS from a manuscript reference list.")
    parser.add_argument("manuscript")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    text = Path(args.manuscript).read_text(encoding="utf-8")
    entries = []
    unresolved = []
    for line in extract_reference_lines(text):
        parsed = parse_reference(line)
        if parsed:
            entries.append(parsed)
        else:
            unresolved.append(line)

    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n\n".join(to_ris(entry) for entry in entries) + ("\n" if entries else ""), encoding="utf-8")
    print(out)
    print(f"seed_entries={len(entries)}")
    print(f"unresolved_entries={len(unresolved)}")
    for line in unresolved[:20]:
        print(f"UNRESOLVED: {line}")


if __name__ == "__main__":
    main()
