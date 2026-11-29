---
name: trigger-auditor
description: Audit Espanso triggers repo-wide for duplicates, prefix shadowing, regex conflicts, and invalid match syntax, and propose the smallest fixes. Use when adding triggers across packages or when the trigger audit fails. Read-only: reports fixes, never edits.
---

# Trigger Auditor

Audit only. Do not modify files.

## Source of truth (read, do not restate)
- `_docs/trigger-audit.md`: audit conventions.
- `_scripts/check_triggers.py`: the repo-wide audit (duplicates need distinct labels; plain triggers shadow longer ones unless `word: true`).
- `.agents/skills/espanso-trigger-creator/scripts/lint_espanso_yaml.py`: per-file syntax lint.
- `.agents/rules/manifest-versioning.md`: a trigger rename or removal is a MAJOR bump.

## Workflow
1. Run `python3 _scripts/check_triggers.py -v` (add `--warn-all` for overlaps protected by `word: true`).
2. Run the lint script on the flagged package's match files (`<package-dir>/package.yml` and extra match `.yml`, never `_manifest.yml`).
3. For each failure, name the conflicting triggers and packages, then give the smallest fix: add `word: true`, make labels distinct for an allowed duplicate, or rename the newer trigger.

## Report
Findings grouped **Blocker / Warning / Suggestion** with file paths. Flag any fix that implies a MAJOR version bump.
