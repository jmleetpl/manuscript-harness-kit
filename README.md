# Manuscript Harness Kit

Reusable Codex package for end-to-end manuscript development.

This kit turns the workflow we used in the KQIPS pneumonia project into a reusable structure that other authors can adapt for:

- different clinical topics
- different datasets
- different model types
- different journals
- different submission requirements

## What is included

- Codex skills for:
  - pre-study literature scouting
  - statistics and model analysis
  - manuscript drafting
  - reference fact-checking
  - reviewer-style gap audit
  - submission formatting
  - journal profile setup
- a plugin scaffold: `plugins/manuscript-harness`
- a configuration-driven project harness
- journal profiles, including IJS
- templates for manuscript, tables, analysis plan, and review logs
- validation scripts for reference order, consistency, and submission manifests
- manuscript engine scripts for pipeline setup and final submission assembly

## Start here

- overview: `README.md`
- step-by-step usage: `TUTORIAL.md`
- 한글 사용 가이드: `TUTORIAL_KO.md`
- Zotero / RIS 연동 안내: `ZOTERO_WORKFLOW_KO.md`
- publish preparation: `PUBLISH_CHECKLIST.md`

## Workflow

1. Set a project config.
2. Choose or create a journal profile.
3. Run `scripts/init_project.py`.
4. Use the staged skills in order:
   - `literature-scout`
   - `stats-analysis`
   - `manuscript-drafting`
   - `reference-factcheck`
   - `reviewer-gap-audit`
   - `submission-formatting`
5. Run the validation scripts before submission packaging.
6. Use the manuscript engine scripts to generate runbooks and clean final folders.

## Quick start

Install Python requirements:

```bash
python3 -m pip install -r requirements.txt
```

Initialize a new project from the example config:

```bash
python3 scripts/init_project.py config/project.example.yaml
```

Validate reference numbering:

```bash
python3 scripts/check_reference_order.py <project-root>/manuscript/manuscript.md
```

Generate a journal-specific submission checklist:

```bash
python3 scripts/build_submission_manifest.py \
  <project-root>/project.snapshot.yaml \
  config/journals/ijs.yaml
```

Generate a stage-by-stage pipeline runbook:

```bash
python3 scripts/run_pipeline.py projects/<slug>/project.snapshot.yaml
```

Assemble a clean final submission folder:

```bash
python3 scripts/assemble_submission_folder.py projects/<slug> config/journals/ijs.yaml
```

Scaffold a new journal profile from explicit settings:

```bash
python3 scripts/create_journal_profile.py "My Target Journal" \
  --double-blind \
  --highlights-required \
  --title-page-required \
  --figure-legends-separate \
  --figures-separate \
  --tables-separate
```

## Configuration model

`config/project.example.yaml` controls:

- topic and study question
- data paths
- outcome definition
- target journal profile
- output root
- preferred reporting language
- whether Korean progress reports should be produced

`config/journals/*.yaml` controls:

- article type
- abstract and body word limits
- reference style
- whether title page, highlights, separate figure legends, and supplementary tables are required
- recommended upload order

## Package structure

```text
manuscript-harness-kit/
├── .agents/
│   ├── plugins/
│   └── skills/
├── plugins/
│   └── manuscript-harness/
├── config/
│   └── journals/
├── scripts/
├── templates/
└── examples/
```

## Notes

- This kit is meant to be cloned into a fresh GitHub repository before publishing.
- The journal profile system is intentionally editable. Add a new YAML file for another journal rather than hard-coding one workflow.
- `create_journal_profile.py` scaffolds a journal profile from explicit settings; automatic web retrieval of author instructions belongs in the future manuscript-engine layer rather than the current harness.
