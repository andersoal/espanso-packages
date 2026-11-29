---
description: Review changed Espanso packages using the shared package-reviewer skill.
---

1. Read `.agents/skills/package-reviewer/SKILL.md` and `AGENTS.md`.
2. // turbo
   Run `git diff` and `git diff --staged` to find changed packages.
3. // turbo
   Run `python3 _scripts/check_triggers.py`.
4. Report findings as Blocker / Warning / Suggestion. Do not modify files.
