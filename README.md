# PublicDiscourse AI Labs

Hands-on AI engineering labs for civic technology: source-grounded web research
agents, deep research with verification, and neutral election-information tooling.

## Labs

| Lab | Project | Demo |
|---|---|---|
| 03 | [Agentic Engineering Control Plane](docs/control-plane.md) | Claude Code, MCP, hooks, worktrees (repo root: `CLAUDE.md`, `.claude/`, `scripts/`) |
| 05 | [Ask-the-Web Agent](labs/05-ask-the-web-agent/) | Perplexity-style cited civic research |
| 06 | [Deep Research Agent](labs/06-deep-research-agent/) | Reasoning + source-grounded reports |
| 07 | [Multimodal Generation Agent](labs/07-multimodal-generation-agent/) | Civic data graphics, election explainers |

A source-grounded RAG assistant for civic datasets (adapted from the same
architecture as the labs above) is planned next.

## Live Projects

- **Lasvue**: Lagos civic data assistant
- **Pollit**: neutral public discourse and election information suite

## Core Principles

- Source-grounded answers with human-verifiable citations
- Neutral civic information — never persuasive, never endorsing candidates or ballot choices
- Reproducible evals
- Agentic development with validation
- Open-source-first architecture

## Build Order

1. **Ask-the-Web Agent** (lab 05) — turns Public Discourse AI into a credible civic research platform.
2. **Deep Research mode** (lab 06) — sourced timelines, claim verification, evidence tables.
3. **Civic RAG assistant** — grounded Q&A over Lagos datasets and election process information.

## Roadmap

| Weeks | Focus |
|---|---|
| 1–2 | Ask-the-Web agent: search planner, tool calling, source reader, claim extractor, citation verifier |
| 3–4 | Deep Research: multi-step planner, verifier loop, report generation, evidence tables, saved reports |
| 5 | Civic RAG assistant: ingestion, cited generation, Ragas evaluation |
| 6 | Multimodal: civic data graphics, election explainer visuals, demos |
