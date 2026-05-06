---
name: reference-factcheck
description: "Use when reference quality matters: checking whether claims match citations, whether references are primary and real, whether numbering follows order of appearance, and whether RIS or manager-ready outputs are needed. Trigger for pre-submission fact-check and reference cleanup."
---

# Reference Factcheck

Use this skill before calling the manuscript final.

## Checklist

1. Confirm that each strong claim points to a source that actually supports it.
2. Prefer PubMed, journal sites, guidelines, and reporting-standard owners as primary sources.
3. Remove or rewrite unsupported novelty claims.
4. Ensure citation numbering follows order of first appearance.
5. Make sure the reference list and in-text citations are in exact sync.

## Harness scripts

Use:

```bash
python3 scripts/check_reference_order.py <project-root>/manuscript/manuscript.md
python3 scripts/check_zotero_setup.py
python3 scripts/zotero_search.py "query"
python3 scripts/zotero_export_ris.py --item-id 123 --output <project-root>/references/exported_refs.ris
python3 scripts/reference_seed_ris.py <project-root>/manuscript/manuscript.md --output <project-root>/references/seed_refs.ris
```

## Outputs

- cleaned citation map
- corrected reference list
- RIS or manager import set if needed
- fact-check memo describing weak or unsupported statements

## Important limitation

RIS generation and Zotero library search are supported here.
Word live citation field insertion is typically a separate Zotero Word-plugin step on the user's machine.
