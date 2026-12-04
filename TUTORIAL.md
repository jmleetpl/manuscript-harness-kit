# Tutorial: Using Manuscript Harness Kit

This tutorial is for someone who wants to use the package from scratch without knowing the internal build history.

It walks through:

1. package setup
2. project initialization
3. literature review setup
4. statistics and outputs
5. manuscript drafting
6. reference and fact-check review
7. journal-specific submission preparation
8. Zotero / RIS handoff

## 1. What this package is for

Use this kit when you want a repeatable manuscript workflow rather than an ad hoc one-off project.

Typical use cases:

- clinical prediction model paper
- registry study
- retrospective cohort manuscript
- journal-targeted submission workflow
- paper with multiple rounds of review, revision, and formatting

## 2. Folder overview

At the top level you will see:

```text
manuscript-harness-kit/
├── .agents/
├── plugins/
├── config/
├── scripts/
├── templates/
├── examples/
├── README.md
├── TUTORIAL.md
└── PUBLISH_CHECKLIST.md
```

The most important folders are:

- `.agents/skills/`
  - staged manuscript workflow skills
- `config/`
  - project settings and journal profiles
- `scripts/`
  - setup and validation utilities
- `templates/`
  - starter manuscript and table files

## 3. Install requirements

From the package root:

```bash
python3 -m pip install -r requirements.txt
```

This installs the lightweight YAML dependency used by the harness scripts.

## 4. Choose a project config

Start from:

- `config/project.example.yaml`

Open it and edit:

- `project.slug`
- `project.title`
- `project.topic`
- `project.study_question`
- `data.primary_dataset`
- `data.dictionary`
- `data.metadata`
- `analysis.primary_outcome`
- `journal.profile`

If you want to see a real-style example, look at:

- `examples/pneumonia_kqips.project.yaml`

## 5. Choose a journal profile

If your target is IJS, keep:

- `config/journals/ijs.yaml`

If you want another journal:

1. copy `config/journals/generic-original-research.yaml`
2. rename it
3. edit the limits and required upload files
4. point `project.example.yaml` to the new profile

This is how the package avoids hard-coding a single journal.

You can also scaffold a profile from explicit settings:

```bash
python3 scripts/create_journal_profile.py "My Target Journal" \
  --double-blind \
  --highlights-required \
  --title-page-required \
  --figure-legends-separate \
  --figures-separate \
  --tables-separate
```

Important:

- this script scaffolds a profile from values you provide
- it does not yet fetch author instructions from the web automatically

## 6. Initialize a new manuscript project

Run:

```bash
python3 scripts/init_project.py config/project.example.yaml
```

This creates a clean project workspace under:

```text
projects/<your-project-slug>/
```

Inside that folder you will get:

- `analysis/`
- `manuscript/`
- `submission/`
- `references/`
- `reports/`
- `review/`
- `figures/`
- `tables/`
- `config/`

Starter files are copied in automatically.

## 7. Start the workflow in the intended order

The recommended order is:

1. `literature-scout`
2. `stats-analysis`
3. `manuscript-drafting`
4. `reference-factcheck`
5. `reviewer-gap-audit`
6. `submission-formatting`

You can find those skills in:

- `.agents/skills/`

### 7A. Literature scout

Use this phase to:

- map prior studies
- identify the gap
- collect evidence for introduction and discussion
- record a search log

Outputs to create:

- `references/research_landscape.md`
- `references/evidence_table.tsv`
- `reports/search_log.md`

### 7B. Stats analysis

Use this phase to:

- define the cohort
- freeze the endpoint
- build models
- run internal validation
- save exact outputs

Recommended outputs:

- `analysis/final_test.csv`
- `analysis/calibration.csv`
- `analysis/subgroups.csv`
- `analysis/operating_points.csv`
- `figures/*.png`
- `reports/<dated-analysis-report>.md`

### 7C. Manuscript drafting

Use this phase to:

- write the abstract
- draft methods and results from saved outputs
- build figure legends
- sync tables and figure labels

Starter files:

- `manuscript/manuscript.md`
- `tables/tables.md`

Important rule:

- write from saved result files, not from memory

### 7D. Reference fact-check

Use this phase to:

- verify claims against references
- make sure references are real and appropriate
- ensure numbering follows order of appearance

Run:

```bash
python3 scripts/check_reference_order.py projects/<slug>/manuscript/manuscript.md
```

If it fails, fix the manuscript before going further.

### 7E. Reviewer gap audit

Use this phase to act like a reviewer or editor.

Look for:

- unsupported claims
- mismatch between text and tables
- mismatch between text and figures
- unclear validation methods
- subgroup over-interpretation
- submission risks

Suggested output:

- `review/review_log_ko.md`
- `reports/<dated-review>.md`

### 7F. Submission formatting

Use this phase only after the manuscript is stable.

Run:

```bash
python3 scripts/check_consistency.py \
  projects/<slug>/manuscript/manuscript.md \
  --journal-profile config/journals/ijs.yaml
```

Then build the journal-specific checklist:

```bash
python3 scripts/build_submission_manifest.py \
  projects/<slug>/project.snapshot.yaml \
  config/journals/ijs.yaml
```

This gives you a clean submission manifest with upload order and expected file types.

## 8. Suggested working pattern for one paper

Here is a simple practical pattern:

1. initialize the project
2. do literature scouting and save the search log
3. run the main analysis and export all key result files
4. draft the manuscript from those files
5. run reference order and consistency checks
6. do a reviewer-style critique
7. revise
8. generate the final submission package

## 9. What to customize for your own use

At minimum, customize:

- project config
- journal profile
- manuscript title
- outcome definition
- output file naming

If you want to publish this kit under your own GitHub account, also customize:

- `plugins/manuscript-harness/.codex-plugin/plugin.json`
- author fields
- repository URL
- homepage
- privacy and terms links if needed

See:

- `PUBLISH_CHECKLIST.md`

## 10. Common mistakes to avoid

- Do not let the outcome definition drift mid-manuscript without clearly renaming the project version.
- Do not claim external validity when you only have within-dataset grouped validation.
- Do not leave placeholder text in title page or declarations.
- Do not let table or figure numbering get out of sync with the manuscript.
- Do not assume one journal's upload logic applies to every journal.

## 11. Minimal end-to-end command summary

```bash
python3 -m pip install -r requirements.txt
python3 scripts/init_project.py config/project.example.yaml
python3 scripts/check_reference_order.py projects/<slug>/manuscript/manuscript.md
python3 scripts/check_consistency.py projects/<slug>/manuscript/manuscript.md --journal-profile config/journals/ijs.yaml
python3 scripts/build_submission_manifest.py projects/<slug>/project.snapshot.yaml config/journals/ijs.yaml
```

## 12. If you want to adapt this package further

Good next extensions:

- add more journal YAML profiles
- add manuscript-to-docx generation scripts
- add slide-generation support
- add dashboard or calculator deployment support
- add automated table and figure consistency checking

That is the intended direction: a reusable research writing harness that can be adapted by topic, dataset, and journal rather than rewritten from scratch each time.

## 13. Zotero and RIS support

This package supports:

- checking for a local Zotero setup
- searching a local Zotero sqlite library
- exporting selected Zotero items to RIS
- building a draft seed RIS from a manuscript reference list (for inspection only; do not import it into Zotero, add items by PMID/DOI instead)

See:

- `ZOTERO_WORKFLOW_KO.md`
- `scripts/check_zotero_setup.py`
- `scripts/zotero_search.py`
- `scripts/zotero_export_ris.py`
- `scripts/reference_seed_ris.py`

Important distinction:

- RIS generation and Zotero import preparation are implemented
- live Word Zotero citation-field insertion is still a separate Zotero Word-plugin step
