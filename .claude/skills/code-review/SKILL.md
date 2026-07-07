---
name: code-review
description: Review a diff for correctness, security, and adherence to repo rules before merge.
---

# Code Review

1. Read the diff (`git diff main...HEAD`).
2. Check against `.claude/rules/` (security, frontend, api-contracts).
3. Verify tests exist and pass (`scripts/test.sh`).
4. Flag: secrets, fabricated citations, missing source grounding, unvalidated tool inputs.
5. Output findings ranked by severity with file:line references.
