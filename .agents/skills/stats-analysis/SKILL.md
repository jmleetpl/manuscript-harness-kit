---
name: stats-analysis
description: Use when the project moves from question framing into cohort construction, statistical analysis, model development, validation, recalibration, subgroup analysis, or figure generation. Trigger for reproducible study analytics, performance reporting, and consistency checks between code and manuscript claims.
---

# Stats Analysis

Use this skill when results must be reproducible and manuscript-ready.

## Core workflow

1. Freeze the outcome definition first.
   Do not compare models built on slightly different event definitions without naming the change clearly.

2. Separate development, validation, and calibration.
   Make the split strategy explicit and document what is tuned on which subset.

3. Prefer exact artifact outputs.
   Save key results as `csv`, figures as stable file names, and narrative notes in `reports/`.

4. Run consistency checks after each major rerun.
   Cohort size, event count, AUROC, calibration, subgroup numbers, and figure labels should match the manuscript before formatting.

5. Distinguish exploratory from confirmatory analyses.
   If a rerun reuses earlier hyperparameters or uses a pragmatic subset, say so directly.

## Expected outputs

- `final_test.csv`
- `calibration.csv`
- `subgroups.csv`
- `operating_points.csv`
- figure files with stable names
- a Korean or English run report summarizing what changed

## Validation hooks

Before submission packaging, run:

```bash
python3 scripts/check_consistency.py <project-root>/manuscript/manuscript.md --journal-profile config/journals/ijs.yaml
```
