---
name: package-author
description: Create or edit a single Espanso package in this repo (package.yml, _manifest.yml, README.md, extra match files). Use when adding or changing triggers, labels, forms, or a whole package, so the result follows the repo's standards, bumps the manifest version, and passes the trigger audit.
---

# Package Author

Work on exactly one package directory per run.

## Source of truth (read, do not restate)
- `AGENTS.md`: package structure, label format, schema header, escaping, metadata rules.
- `.agents/rules/manifest-versioning.md`: MAJOR/MINOR/PATCH bump rules.
- `_example-package/`: reference layout.
- `.agents/skills/espanso-trigger-creator/`: match syntax, forms, regex, shell vars (`references/`), plus `scripts/scaffold_espanso_trigger.py`.

## Workflow
1. Read the sources above, then the target package's `_manifest.yml`, `package.yml`, and `README.md`.
2. Make the change (new package: copy `_example-package/`).
3. Bump `_manifest.yml` `version` per the versioning rule, in the same change.
4. Update `README.md` so it lists every trigger.
5. Validate:
   - `python3 .agents/skills/espanso-trigger-creator/scripts/lint_espanso_yaml.py <package-dir>/package.yml` (match files only: `<package-dir>/package.yml` and any extra match `.yml`; never `_manifest.yml`, the linter rejects it)
   - `python3 _scripts/check_triggers.py`
   - `python3 _scripts/check_manifest_bumps.py` (every changed package must have a bumped `_manifest.yml` version)
6. Fix what either reports for your package.

## Report
Files changed, old to new version with the reason, and the output of both checks.
