#!/usr/bin/env python3
from __future__ import annotations

import argparse
import re
from pathlib import Path

import yaml


def normalize_id(raw: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", raw.strip().lower()).strip("-")
    return slug or "journal-profile"


def main() -> None:
    parser = argparse.ArgumentParser(description="Create a journal YAML profile from explicit settings.")
    parser.add_argument("display_name", help="Human-readable journal name")
    parser.add_argument("--id", default=None, help="Journal id / filename stem")
    parser.add_argument("--article-type", default="Original Research")
    parser.add_argument("--abstract-limit", type=int, default=350)
    parser.add_argument("--body-limit", type=int, default=5000)
    parser.add_argument("--double-blind", action="store_true")
    parser.add_argument("--highlights-required", action="store_true")
    parser.add_argument("--title-page-required", action="store_true")
    parser.add_argument("--figure-legends-separate", action="store_true")
    parser.add_argument("--figures-separate", action="store_true")
    parser.add_argument("--tables-separate", action="store_true")
    parser.add_argument("--supplementary-allowed", action="store_true")
    parser.add_argument("--citation-style", default="numeric-in-order-of-appearance")
    parser.add_argument("--output-dir", default=None)
    parser.add_argument("--guideline-notes", default=None, help="Optional path to raw journal notes or copied guide text")
    args = parser.parse_args()

    package_root = Path(__file__).resolve().parents[1]
    output_dir = Path(args.output_dir).resolve() if args.output_dir else package_root / "config" / "journals"
    output_dir.mkdir(parents=True, exist_ok=True)

    journal_id = normalize_id(args.id or args.display_name)
    outpath = output_dir / f"{journal_id}.yaml"

    payload = {
        "journal": {
            "id": journal_id,
            "display_name": args.display_name,
            "article_type": args.article_type,
            "double_blind_review": args.double_blind,
            "citation_style": args.citation_style,
            "citation_rendering": "bracketed_numeric",
            "abstract_word_limit": args.abstract_limit,
            "body_word_limit_excluding_references": args.body_limit,
            "highlights_required": args.highlights_required,
            "title_page_required": args.title_page_required,
            "figure_legends_separate": args.figure_legends_separate,
            "figures_separate": args.figures_separate,
            "tables_separate": args.tables_separate,
            "supplementary_allowed": args.supplementary_allowed,
            "upload_order": [
                "title_page",
                "blinded_main_manuscript" if args.double_blind else "main_manuscript",
                "highlights" if args.highlights_required else "main_tables",
                "main_tables",
                "supplementary_tables",
                "figure_legends",
                "figures",
                "references_ris",
            ],
            "expected_files": {
                "title_page": {
                    "required": args.title_page_required,
                    "preferred_names": ["title_page.docx", "title_page.pdf"],
                },
                "blinded_main_manuscript": {
                    "required": args.double_blind,
                    "preferred_names": ["main_blinded_manuscript.docx", "main_blinded_manuscript.pdf"],
                },
                "main_manuscript": {
                    "required": not args.double_blind,
                    "preferred_names": ["main_manuscript.docx", "main_manuscript.pdf"],
                },
                "highlights": {
                    "required": args.highlights_required,
                    "preferred_names": ["highlights.docx", "highlights.pdf"],
                },
                "main_tables": {
                    "required": args.tables_separate,
                    "preferred_names": ["tables_main.docx", "tables_main.pdf"],
                },
                "supplementary_tables": {
                    "required": False,
                    "preferred_names": ["supplementary_tables.docx", "supplementary_tables.pdf"],
                },
                "figure_legends": {
                    "required": args.figure_legends_separate,
                    "preferred_names": ["figure_legends.docx", "figure_legends.pdf"],
                },
                "figures": {
                    "required": args.figures_separate,
                    "preferred_names": ["figures.pdf"],
                },
                "references_ris": {
                    "required": False,
                    "preferred_names": ["references.ris"],
                },
            },
        }
    }
    if args.guideline_notes:
        payload["journal"]["guideline_notes_path"] = str(Path(args.guideline_notes).resolve())

    outpath.write_text(yaml.safe_dump(payload, sort_keys=False, allow_unicode=True), encoding="utf-8")
    print(outpath)


if __name__ == "__main__":
    main()
