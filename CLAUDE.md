# Project Context

This repository contains AI labs and production demos for:

- Lasvue: Lagos State data portal and civic data assistant
- Pollit: public discourse and election information suite
- OpenShift Almanac: OpenShift learning, migration, and platform engineering assistant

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
- Every RAG answer must cite retrieved sources.
- Pollit must remain neutral, factual, and non-persuasive.
- OpenShift Almanac answers must distinguish official Red Hat documentation from community guidance.
- All generated code must pass lint, tests, and type checks.

## Repo Layout

- `labs/01-llm-foundations/` — data → tokenizer → tiny Transformer → decoding
- `labs/02-post-training-evals/` — SFT, LoRA, reward models, DPO/PPO concepts, eval harness
- `labs/04-rag-support-chatbot/` — production-style RAG assistant (OpenShift Almanac first)
- `labs/05-ask-the-web-agent/` — Perplexity-style cited web research agent
- `labs/06-deep-research-agent/` — multi-step research with verification and reports
- `labs/07-multimodal-generation-agent/` — image/diagram/storyboard content studio
- `.claude/`, `scripts/` — Lab 03: the agentic engineering control plane (this file is part of it)
