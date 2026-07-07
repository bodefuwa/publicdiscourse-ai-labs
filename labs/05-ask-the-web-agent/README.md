# Lab 05: Ask-the-Web Agent

Perplexity-style web research agent for Lasvue and Pollit: searches, reads sources,
extracts and verifies claims, and produces cited structured answers. For Pollit it
never recommends whom to vote for — it summarizes, cites, and explains uncertainty.

## Architecture

```
User question → classify intent → decide tools → search web → open sources
→ extract claims → deduplicate → verify → synthesize → cite → confidence/limitations
```

## Workflows

- **Prompt chaining**: question → search plan → source reading → claim extraction → answer
- **Routing**: current events → web search; project docs → RAG; data questions → database
- **Parallelization**: official / news / dataset search agents + verifier + writer
- **Reflection**: draft → citation checker → missing-source detector → neutrality checker

## Deliverable

Search UI with cited answer, source cards, claim table, "what changed recently"
section, and confidence/limitations notes.
