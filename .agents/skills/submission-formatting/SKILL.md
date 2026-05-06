---
name: submission-formatting
description: Use when converting a stable manuscript into a journal-ready submission package with title page, blinded manuscript, highlights, figure legends, tables, supplementary files, and upload ordering. Trigger for final packaging, PDF checks, and journal-specific formatting constraints.
---

# Submission Formatting

Use this skill after the manuscript is internally stable.

## Rules

1. Journal profile controls the package.
   Do not hard-code one journal workflow unless the profile says so.

2. Keep review copies separate from upload copies.
   Review PDFs can be integrated; submission files are often separate.

3. Validate before packaging.
   Reference order, placeholders, figure existence, and word limits should be checked first.

## Harness scripts

Use:

```bash
python3 scripts/check_consistency.py <project-root>/manuscript/manuscript.md --journal-profile config/journals/ijs.yaml
python3 scripts/build_submission_manifest.py <project-root>/project.snapshot.yaml config/journals/ijs.yaml
```

## Output expectation

Produce a clean `submission/` folder with one upload-ready file set and one optional integrated review copy.
