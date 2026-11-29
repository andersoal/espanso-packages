---
description: Create or edit one Espanso package using the shared package-author skill.
---

1. Read `.agents/skills/package-author/SKILL.md`, `AGENTS.md`, and `.agents/rules/manifest-versioning.md`.
2. Make the requested change in a single package directory, bump its `_manifest.yml` version, and update its `README.md`.
3. // turbo
   Run `python3 _scripts/check_triggers.py` and the lint script named in the skill, then fix any findings.
