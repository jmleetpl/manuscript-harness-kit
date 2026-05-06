---
name: literature-scout
description: Use when starting a manuscript project, framing a study question, surveying existing literature, mapping novelty claims, or building a documented evidence table before statistics or drafting. Trigger for pre-study research, gap analysis, related-work synthesis, and journal-aware background building.
---

# Literature Scout

Use this skill before modeling or drafting when the team needs a clean map of prior work.

## Workflow

1. Define the clinical question in a structured way.
   Capture population, setting, outcome, comparator or baseline standard, and why the question matters clinically.

2. Search primary sources first.
   Prefer PubMed, major journal sites, registry or guideline owners, and official reporting standards. Avoid strong novelty claims until the underlying citations are verified.

3. Record the search strategy.
   Save database names, search terms, date filters, and inclusion logic in the project `references/` or `reports/` folder.

4. Build an evidence table.
   For each candidate paper, capture study design, cohort, outcome definition, model type, validation type, calibration reporting, limitations, and why it matters to the current manuscript.

5. Write conservative novelty language.
   Use phrasing like "to our knowledge" only after a documented search and fact-check pass.

## Deliverables

- `research_landscape.md`
- `evidence_table.tsv` or `.csv`
- `novelty_claims.md`
- `search_log.md`

## Use with the harness

Use the project config and templates in:

- `config/project.example.yaml`
- `templates/analysis_plan.md`
- `templates/review_log_ko.md`

If the project is not initialized yet, run:

```bash
python3 scripts/init_project.py config/project.example.yaml
```
