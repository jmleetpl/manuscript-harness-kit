---
name: manuscript-pipeline
description: Use when the user wants the full manuscript workflow orchestrated from setup through literature review, analysis, drafting, fact-checking, review, and submission formatting. Trigger for end-to-end paper projects that should follow a repeatable harness rather than one-off ad hoc steps.
---

# Manuscript Pipeline

This is the orchestration skill for the package.

## Flow

1. Initialize or inspect the project config.
2. Confirm the target journal profile.
3. Route the work through these skills in order:
   - `literature-scout`
   - `stats-analysis`
   - `manuscript-drafting`
   - `reference-factcheck`
   - `reviewer-gap-audit`
   - `submission-formatting`
4. Save dated progress reports in the project `reports/` folder.
5. Keep one final `submission/` directory clean and separate from exploratory files.

## Harness commands

```bash
python3 scripts/init_project.py config/project.example.yaml
python3 scripts/check_reference_order.py <project-root>/manuscript/manuscript.md
python3 scripts/check_consistency.py <project-root>/manuscript/manuscript.md --journal-profile config/journals/ijs.yaml
python3 scripts/build_submission_manifest.py <project-root>/project.snapshot.yaml config/journals/ijs.yaml
```

## Guardrails

- Keep journal requirements in YAML, not in hard-coded prompts.
- Keep topic and dataset details in project config, not in skill text.
- Do not mark a manuscript final until reference order, figures, tables, and placeholders all pass.
