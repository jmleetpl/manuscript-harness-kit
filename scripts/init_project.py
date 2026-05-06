#!/usr/bin/env python3
from __future__ import annotations

import argparse
import shutil
from pathlib import Path

import yaml


TEMPLATES = [
    "manuscript.md",
    "tables.md",
    "analysis_plan.md",
    "review_log_ko.md",
    "journal_notes.md",
]


def load_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def write_text(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Initialize a manuscript project workspace from config.")
    parser.add_argument("config", help="Path to project YAML config")
    parser.add_argument("--package-root", default=None, help="Package root override")
    args = parser.parse_args()

    config_path = Path(args.config).resolve()
    package_root = Path(args.package_root).resolve() if args.package_root else Path(__file__).resolve().parents[1]
    cfg = load_yaml(config_path)

    slug = cfg["project"]["slug"]
    output_root = (package_root / cfg["paths"]["output_root"]).resolve()
    project_root = output_root / slug

    subdirs = [
        "analysis",
        "manuscript",
        "submission",
        "references",
        "reports",
        "review",
        "figures",
        "tables",
        "config",
    ]
    for subdir in subdirs:
        (project_root / subdir).mkdir(parents=True, exist_ok=True)

    template_root = package_root / "templates"
    copy_map = {
        "manuscript.md": project_root / "manuscript" / "manuscript.md",
        "tables.md": project_root / "tables" / "tables.md",
        "analysis_plan.md": project_root / "analysis" / "analysis_plan.md",
        "review_log_ko.md": project_root / "review" / "review_log_ko.md",
        "journal_notes.md": project_root / "submission" / "journal_notes.md",
    }
    for src_name, dest in copy_map.items():
        shutil.copy2(template_root / src_name, dest)

    snapshot = project_root / "project.snapshot.yaml"
    shutil.copy2(config_path, snapshot)

    summary = "\n".join(
        [
            f"# {cfg['project']['title']}",
            "",
            f"- slug: `{slug}`",
            f"- topic: `{cfg['project']['topic']}`",
            f"- study design: `{cfg['project']['study_design']}`",
            f"- primary outcome: `{cfg['analysis']['primary_outcome']}`",
            f"- target journal: `{cfg['journal']['target_name']}`",
            f"- journal profile: `{cfg['journal']['profile']}`",
            "",
            "## Created folders",
            "",
            *[f"- `{name}/`" for name in subdirs],
        ]
    )
    write_text(project_root / "README_PROJECT.md", summary + "\n")

    print(project_root)


if __name__ == "__main__":
    main()
