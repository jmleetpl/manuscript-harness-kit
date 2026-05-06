#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

import yaml


def load_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a journal-specific submission manifest.")
    parser.add_argument("project_config", help="Path to project snapshot/config")
    parser.add_argument("journal_profile", help="Path to journal YAML profile")
    parser.add_argument("--output", default=None, help="Output markdown path")
    args = parser.parse_args()

    project = load_yaml(Path(args.project_config))
    journal = load_yaml(Path(args.journal_profile))["journal"]
    output = Path(args.output) if args.output else Path(args.project_config).resolve().parent / "submission_manifest.md"

    lines = [
        f"# Submission Manifest: {project['project']['title']}",
        "",
        f"- target journal: `{journal['display_name']}`",
        f"- article type: `{journal['article_type']}`",
        f"- abstract limit: `{journal.get('abstract_word_limit', 'n/a')}`",
        f"- body limit excluding references: `{journal.get('body_word_limit_excluding_references', 'n/a')}`",
        f"- citation style: `{journal['citation_style']}`",
        "",
        "## Required upload order",
        "",
    ]
    for idx, item in enumerate(journal.get("upload_order", []), start=1):
        lines.append(f"{idx}. `{item}`")

    lines.extend(["", "## Expected files", ""])
    for key, meta in journal.get("expected_files", {}).items():
        lines.append(f"- `{key}`: required={meta.get('required', False)}; preferred names={', '.join(meta.get('preferred_names', []))}")

    output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(output)


if __name__ == "__main__":
    main()
