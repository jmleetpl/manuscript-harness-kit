#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

import yaml


STAGES = [
    {
        "id": "01_literature_scout",
        "skill": "literature-scout",
        "goal": "Map prior literature, novelty claims, and search strategy.",
        "inputs": ["project config", "topic", "study question", "target journal scope"],
        "outputs": [
            "references/research_landscape.md",
            "references/evidence_table.tsv",
            "reports/search_log.md",
        ],
    },
    {
        "id": "02_stats_analysis",
        "skill": "stats-analysis",
        "goal": "Define the cohort, build analyses, and export exact numeric artifacts.",
        "inputs": ["dataset", "dictionary", "metadata", "analysis plan"],
        "outputs": [
            "analysis/final_test.csv",
            "analysis/calibration.csv",
            "analysis/subgroups.csv",
            "figures/",
        ],
    },
    {
        "id": "03_manuscript_drafting",
        "skill": "manuscript-drafting",
        "goal": "Draft the manuscript, tables, and figure legends from saved outputs.",
        "inputs": ["analysis outputs", "journal profile", "templates"],
        "outputs": [
            "manuscript/manuscript.md",
            "tables/tables.md",
            "submission/journal_notes.md",
        ],
    },
    {
        "id": "04_reference_factcheck",
        "skill": "reference-factcheck",
        "goal": "Check references, numbering, source validity, and RIS handoff.",
        "inputs": ["manuscript", "reference list", "Zotero or RIS workflow"],
        "outputs": [
            "references/seed_refs.ris",
            "reports/reference_audit.md",
        ],
    },
    {
        "id": "05_reviewer_gap_audit",
        "skill": "reviewer-gap-audit",
        "goal": "Perform a reviewer-style critique and identify weak spots.",
        "inputs": ["manuscript", "tables", "figures", "analysis outputs"],
        "outputs": [
            "review/review_log_ko.md",
            "reports/editorial_audit.md",
        ],
    },
    {
        "id": "06_submission_formatting",
        "skill": "submission-formatting",
        "goal": "Validate and assemble final journal-specific submission files.",
        "inputs": ["journal profile", "final manuscript", "final figures", "final tables"],
        "outputs": [
            "submission/final_submission/",
            "submission/submission_manifest.md",
        ],
    },
]


def load_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def dump_yaml(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(yaml.safe_dump(payload, sort_keys=False, allow_unicode=True), encoding="utf-8")


def build_stage_brief(project: dict, journal: dict, stage: dict) -> str:
    return "\n".join(
        [
            f"# {stage['id']}",
            "",
            f"- skill: `{stage['skill']}`",
            f"- goal: {stage['goal']}",
            f"- project: `{project['project']['title']}`",
            f"- topic: `{project['project']['topic']}`",
            f"- study question: `{project['project']['study_question']}`",
            f"- target journal: `{journal['journal']['display_name']}`",
            "",
            "## Inputs",
            "",
            *[f"- {item}" for item in stage["inputs"]],
            "",
            "## Expected outputs",
            "",
            *[f"- {item}" for item in stage["outputs"]],
            "",
            "## Notes",
            "",
            "- Save a dated progress report after finishing this stage.",
            "- Prefer exact artifact outputs over free-form summaries.",
            "- If claims change, update manuscript text and review logs together.",
            "",
        ]
    ) + "\n"


def build_runbook(project: dict, journal: dict) -> str:
    lines = [
        f"# Pipeline Runbook: {project['project']['title']}",
        "",
        f"- slug: `{project['project']['slug']}`",
        f"- topic: `{project['project']['topic']}`",
        f"- primary outcome: `{project['analysis']['primary_outcome']}`",
        f"- target journal: `{journal['journal']['display_name']}`",
        f"- citation style: `{journal['journal']['citation_style']}`",
        "",
        "## Stage order",
        "",
    ]
    for idx, stage in enumerate(STAGES, start=1):
        lines.append(f"{idx}. `{stage['id']}` via `{stage['skill']}`")
        lines.append(f"   goal: {stage['goal']}")
    lines.extend(
        [
            "",
            "## Validation commands",
            "",
            "```bash",
            "python3 scripts/check_reference_order.py <project-root>/manuscript/manuscript.md",
            "python3 scripts/check_consistency.py <project-root>/manuscript/manuscript.md --journal-profile <journal-yaml>",
            "python3 scripts/build_submission_manifest.py <project-root>/project.snapshot.yaml <journal-yaml>",
            "```",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate a pipeline runbook and stage briefs from project + journal config.")
    parser.add_argument("project_config", help="Path to project config or project snapshot YAML")
    parser.add_argument("--journal-profile", default=None, help="Override journal profile path")
    parser.add_argument("--project-root", default=None, help="Project root override")
    args = parser.parse_args()

    project_config = Path(args.project_config).resolve()
    package_root = Path(__file__).resolve().parents[1]
    project = load_yaml(project_config)

    if args.journal_profile:
        journal_path = Path(args.journal_profile).resolve()
    else:
        journal_path = (package_root / project["journal"]["profile"]).resolve()
    journal = load_yaml(journal_path)

    if args.project_root:
        project_root = Path(args.project_root).resolve()
    else:
        project_root = project_config.parent if project_config.name == "project.snapshot.yaml" else (package_root / project["paths"]["output_root"] / project["project"]["slug"]).resolve()

    pipeline_dir = project_root / "pipeline"
    briefs_dir = pipeline_dir / "stage_briefs"
    briefs_dir.mkdir(parents=True, exist_ok=True)

    for stage in STAGES:
        (briefs_dir / f"{stage['id']}.md").write_text(build_stage_brief(project, journal, stage), encoding="utf-8")

    (pipeline_dir / "pipeline_runbook.md").write_text(build_runbook(project, journal), encoding="utf-8")

    state = {
        "project_slug": project["project"]["slug"],
        "target_journal": journal["journal"]["display_name"],
        "journal_profile": str(journal_path),
        "stages": [{"id": stage["id"], "skill": stage["skill"], "status": "pending"} for stage in STAGES],
    }
    dump_yaml(pipeline_dir / "pipeline_state.yaml", state)
    print(pipeline_dir)


if __name__ == "__main__":
    main()
