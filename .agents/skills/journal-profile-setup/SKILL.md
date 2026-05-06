---
name: journal-profile-setup
description: Use when adapting the manuscript harness to a specific target journal, adding or editing journal guidance, or changing word limits, file requirements, blinded-review rules, or upload ordering. Trigger whenever the target journal changes or a new submission profile is needed.
---

# Journal Profile Setup

Use this skill whenever the target journal changes.

## Profile model

Each journal profile should declare:

- journal name
- article type
- review blinding
- abstract and body limits
- citation style
- whether title page, highlights, legends, tables, figures, and supplements are required
- upload order

## How to add a journal

1. Copy `config/journals/generic-original-research.yaml`.
2. Rename it to the target journal id.
3. Edit limits and required files.
4. Point the project config to the new profile.
5. Re-run submission checks.

## Existing example

Use `config/journals/ijs.yaml` as the concrete example.
