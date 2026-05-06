#!/usr/bin/env python3
from __future__ import annotations

import argparse
import shutil
from pathlib import Path

import yaml


def load_yaml(path: Path) -> dict:
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def find_first_match(search_root: Path, preferred_names: list[str]) -> Path | None:
    all_files = [path for path in search_root.rglob("*") if path.is_file()]
    lower_lookup = {path.name.lower(): path for path in all_files}
    for name in preferred_names:
        match = lower_lookup.get(name.lower())
        if match:
            return match
    for name in preferred_names:
        target_stem = Path(name).stem.lower()
        target_suffix = Path(name).suffix.lower()
        normalized = target_stem.replace("-", "_")
        for path in all_files:
            stem = path.stem.lower().replace("-", "_")
            suffix = path.suffix.lower()
            if suffix == target_suffix and (
                stem == normalized
                or stem.endswith(normalized)
                or normalized in stem
            ):
                return path
    return None


def main() -> None:
    parser = argparse.ArgumentParser(description="Assemble a clean journal submission folder from project outputs.")
    parser.add_argument("project_root", help="Project root created by init_project.py")
    parser.add_argument("journal_profile", help="Journal YAML profile")
    parser.add_argument("--source-dir", default=None, help="Optional explicit source directory containing final outputs")
    args = parser.parse_args()

    project_root = Path(args.project_root).resolve()
    journal = load_yaml(Path(args.journal_profile).resolve())["journal"]
    source_dir = Path(args.source_dir).resolve() if args.source_dir else project_root / "submission"

    final_root = project_root / "submission" / "final_submission"
    upload_dir = final_root / "UPLOAD_FILES"
    figure_dir = final_root / "FIGURES_INDIVIDUAL"
    upload_dir.mkdir(parents=True, exist_ok=True)
    figure_dir.mkdir(parents=True, exist_ok=True)

    report_lines = [
        f"# Final Submission Folder: {journal['display_name']}",
        "",
        f"- source directory: `{source_dir}`",
        "",
        "## File status",
        "",
    ]

    for order_index, item in enumerate(journal.get("upload_order", []), start=1):
        meta = journal.get("expected_files", {}).get(item, {})
        preferred = meta.get("preferred_names", [])
        found = find_first_match(source_dir, preferred) if preferred else None
        if found:
            ext = found.suffix.lower()
            target = upload_dir / f"{order_index:02d}_{item}{ext}"
            shutil.copy2(found, target)
            report_lines.append(f"- `{item}`: copied from `{found.name}`")
        else:
            report_lines.append(f"- `{item}`: MISSING")

    figure_candidates = [path for path in source_dir.rglob("*") if path.is_file() and path.suffix.lower() in {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".pdf"}]
    for path in sorted(figure_candidates):
        if path.parent.name.lower().startswith("figure") or path.name.lower().startswith("figure"):
            shutil.copy2(path, figure_dir / path.name)

    (final_root / "README_FINAL_SUBMISSION.md").write_text("\n".join(report_lines) + "\n", encoding="utf-8")
    print(final_root)


if __name__ == "__main__":
    main()
