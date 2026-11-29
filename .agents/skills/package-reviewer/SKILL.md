---
name: package-reviewer
description: Review changed Espanso packages against the repo's standards before commit or merge. Use after edits to check the manifest version bump, labels, schema header, README coverage, escaping, and trigger audit. Read-only: reports findings, never edits.
---

# Package Reviewer

Review only. Do not modify files.

## Source of truth (read, do not restate)
- `AGENTS.md`: structure, labels, schema header, escaping, metadata.
- `.agents/rules/manifest-versioning.md`: expected bump for the kind of change.
- `.agents/skills/espanso-trigger-creator/references/patterns-and-pitfalls.md`: common match mistakes.

## Workflow
1. Find changed packages from `git diff` and `git diff --staged` (or the PR diff).
2. For each package, check every rule in `AGENTS.md`, plus:
   - `_manifest.yml` `version` bumped correctly; `name` equals the directory name.
   - `README.md` lists all added, renamed, or removed triggers.
3. Run:
   - `python3 .agents/skills/espanso-trigger-creator/scripts/lint_espanso_yaml.py <package-dir>/package.yml` (match files only: `<package-dir>/package.yml` and any extra match `.yml`; never `_manifest.yml`, the linter rejects it)
   - `python3 _scripts/check_triggers.py`
   - `python3 _scripts/check_manifest_bumps.py` (every changed package must have a bumped `_manifest.yml` version)

## Report
Findings grouped **Blocker / Warning / Suggestion**, each with `file:line` and a concrete fix. If nothing is found, say so in one line.
