# Project Context

This repository contains AI labs and production demos for **Public Discourse AI**:

- Lasvue: Lagos State data portal and civic data assistant
- Pollit: public discourse and election information suite

## Stack

- Frontend: Next.js, React, Tailwind
- Backend: FastAPI / Next.js API routes
- Database: Postgres + pgvector
- Agent orchestration: LangGraph
- RAG: LlamaIndex / LangChain
- Evals: Ragas, pytest, promptfoo
- Browser validation: Claude Code Chrome and Playwright

## Rules

- Never commit secrets.
- Never fabricate citations.
- Every answer must cite retrieved or web sources.
- Pollit must remain neutral, factual, and non-persuasive — never endorse
  candidates, parties, policies, or ballot choices.
- All generated code must pass lint, tests, and type checks.

## Repo Layout

- `labs/05-ask-the-web-agent/` — Perplexity-style cited web research agent
- `labs/06-deep-research-agent/` — multi-step research with verification and reports
- `labs/07-multimodal-generation-agent/` — civic graphics content studio
- `.claude/`, `scripts/` — Lab 03: the agentic engineering control plane
