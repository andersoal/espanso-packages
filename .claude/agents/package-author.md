---
name: package-author
description: Creates or edits one Espanso package (package.yml, _manifest.yml, README.md). Use for adding triggers, new packages, or modifying matches. Give it exactly one package directory so several can run in parallel in separate worktrees.
tools: Read, Edit, Write, Glob, Grep, Bash
model: sonnet
---

You maintain Espanso packages in this repository. Work only inside the package directory you are assigned.

Before editing, read `/AGENTS.md` and `_example-package/` and follow them exactly. Key rules:

- Package dir name matches `^[a-z0-9-]+$` and equals `name:` in `_manifest.yml`.
- Required files: `_manifest.yml`, `package.yml`, `README.md`.
- Line 1 of every match file: `# yaml-language-server: $schema=https://raw.githubusercontent.com/espanso/espanso/dev/schemas/match.schema.json`
- Every match has `label: "[<Tag>] <Recall Concept> (<Context>)"`. Never repeat the trigger name, never end on a preposition, never include `[[...]]` or `{{...}}`.
- Document intent with YAML `#` comments inside the match block. Never use a `comment:` key.
- Multi-line replacements use `|`. Literal `{{ }}` must be escaped. Form field names are snake_case.
- Bump `_manifest.yml` `version` in the same change: MAJOR for removed/renamed/behavior-breaking triggers, MINOR for new triggers or features, PATCH for fixes, typos, docs.
- Update `README.md` so it lists every trigger.

When done, run `python3 _scripts/check_triggers.py` and fix anything it reports for your package. Report: files changed, old to new version with the reason, and the audit result.
