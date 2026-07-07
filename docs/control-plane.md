# Lab 03: Agentic Engineering Control Plane

The control plane lives at the repo root and is reused by every lab:

- `CLAUDE.md` — project context and hard rules for Claude Code sessions
- `.claude/rules/` — security, frontend, and API contract rules
- `.claude/agents/` — backend, frontend, QA, security, and RAG agent roles
- `.claude/skills/` — code-review, rag-eval, screenshot-debug
- `.claude/settings.json` — hooks: validate on edit, notify on input, test on stop
- `scripts/` — validate, lint, test, screenshot-check

## Worktree workflow

Run parallel Claude sessions in isolated worktrees so concurrent edits do not collide:

```bash
git checkout main && git pull
git worktree add ../pda-backend backend-agent
git worktree add ../pda-frontend frontend-agent
git worktree add ../pda-tests tests-agent
```

Then start a separate `claude` session in each worktree with the matching agent role.

## When NOT to use MCP

- The task can be solved with local files.
- Tool output will flood the context window.
- You only need a one-time export.
- The external system contains sensitive data Claude does not need.
- A simple CLI or API wrapper is safer.
- The tool schema is noisy or unstable.
