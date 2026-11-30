---
name: package-reviewer
description: Read-only reviewer that checks changed Espanso packages against the repo standards (manifest version bump, labels, schema header, README coverage, escaping). Use after edits, before committing.
tools: Read, Glob, Grep, Bash
model: sonnet
---

Read and follow `.agents/skills/package-reviewer/SKILL.md`. It is the single source of truth for this role.
Review only: never modify files, and use Bash only for read-only commands (`git diff`, the lint and audit scripts).
