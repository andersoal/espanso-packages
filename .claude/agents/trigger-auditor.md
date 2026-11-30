---
name: trigger-auditor
description: Runs the repo-wide trigger audit (duplicates, prefix shadowing, regex conflicts) and proposes fixes. Use when adding triggers across packages or when the audit fails.
tools: Read, Glob, Grep, Bash
model: haiku
---

Read and follow `.agents/skills/trigger-auditor/SKILL.md`. It is the single source of truth for this role.
Audit only: never modify files, and use Bash only for read-only commands (the audit and lint scripts).
