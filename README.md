# PublicDiscourse AI Labs

Hands-on AI engineering projects covering LLM foundations, post-training, evaluation, RAG, agents, MCP, deep research, multimodal generation, and agentic engineering.

## Projects

| Lab | Project | Demo |
|---|---|---|
| 01 | [LLM Foundations Playground](labs/01-llm-foundations/) | Tokenization, tiny Transformer, decoding |
| 02 | [Post-Training & Evals](labs/02-post-training-evals/) | SFT, LoRA, reward models, evals |
| 03 | [Agentic Engineering Control Plane](docs/control-plane.md) | Claude Code, MCP, hooks, worktrees (lives at repo root: `CLAUDE.md`, `.claude/`, `scripts/`) |
| 04 | [RAG Support Chatbot](labs/04-rag-support-chatbot/) | OpenShift Almanac support bot |
| 05 | [Ask-the-Web Agent](labs/05-ask-the-web-agent/) | Perplexity-style cited search |
| 06 | [Deep Research Agent](labs/06-deep-research-agent/) | Reasoning + source-grounded reports |
| 07 | [Multimodal Generation Agent](labs/07-multimodal-generation-agent/) | Image, video, diagrams, storyboards |

## Live Projects

- **Lasvue**: Lagos civic data assistant
- **Pollit**: neutral public discourse and election information suite
- **OpenShift Almanac**: OpenShift learning and migration assistant

## Core Principles

- Source-grounded answers
- Human-verifiable citations
- Neutral civic information
- Reproducible evals
- Agentic development with validation
- Open-source-first architecture

## Foundation Stack

```
Frontend:       Next.js, React, Tailwind, shadcn/ui
Backend:        FastAPI or Next.js API routes
Database:       Postgres + pgvector
Vector DB:      Qdrant, Chroma, or pgvector
LLM APIs:       OpenAI Responses API, Anthropic Claude
Local models:   Ollama, vLLM, Qwen, DeepSeek, Gemma
RAG:            LlamaIndex, LangChain, LangGraph
Evaluation:     Ragas, pytest, promptfoo, lm-evaluation-harness
Crawling:       Playwright, trafilatura, Common Crawl samples
Training:       PyTorch, HF Transformers, Tokenizers, Datasets, PEFT, TRL
Agent tooling:  MCP, Claude Code, OpenAI tool calling
Browser QA:     Claude Code Chrome integration, Playwright
CI/CD:          GitHub Actions
Deployment:     Vercel, AWS Amplify, Render, Fly.io, or OpenShift
```

## Build Order

1. **OpenShift Almanac RAG Support Chatbot** (lab 04) — immediately useful, aligns with the existing OpenShift audience.
2. **Agentic Engineering Control Plane** (lab 03, repo root) — the reusable development engine for all future projects.
3. **Ask-the-Web Agent** (lab 05) — turns Public Discourse AI into a credible civic research platform.

See [docs/12-week-plan.md](docs/12-week-plan.md) for the full schedule and [docs/five-pillars.md](docs/five-pillars.md) for the agentic engineering principles this repo follows.
