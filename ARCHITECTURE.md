# Architecture

The package is intentionally split into two layers.

## 1. Harness layer

This is the stable foundation.

It includes:

- project config
- journal profiles
- templates
- validation scripts
- staged skills
- plugin metadata

Main goal:

- give every manuscript project the same clean structure
- keep formatting and validation logic reusable

## 2. Manuscript engine layer

This is the automation layer that sits on top of the harness.

It includes:

- pipeline runner
- stage briefs
- journal profile generator
- clean submission folder assembler

Main goal:

- turn a topic, dataset, and target journal into a guided production workflow
- reduce manual setup
- keep outputs organized and auditable

## Why the split matters

If automation and infrastructure are mixed into one monolith:

- journal-specific logic gets tangled with project scaffolding
- debugging becomes harder
- it is difficult to support both manual and automated workflows

With the split:

- the harness still works even if automation is imperfect
- the engine can grow without destabilizing the core structure
- users can choose manual, semi-automated, or highly automated usage

## Current implementation state

Harness:

- already usable

Engine:

- now includes:
  - `scripts/run_pipeline.py`
  - `scripts/create_journal_profile.py`
  - `scripts/assemble_submission_folder.py`
- still does not fully automate:
  - statistical analysis from arbitrary datasets
  - manuscript writing from raw outputs alone
  - live Zotero Word field insertion
  - automatic web fetching and parsing of journal instructions

## Long-term target

The long-term product is:

1. user sets a project config
2. user gives data path, topic, and target journal
3. engine creates a structured project workspace
4. engine builds stage briefs and execution scaffolds
5. staged skills or agents complete the work
6. validation scripts confirm consistency
7. final journal-specific submission folder is assembled

That target is why the engine is built as a layer above the harness rather than replacing it.
