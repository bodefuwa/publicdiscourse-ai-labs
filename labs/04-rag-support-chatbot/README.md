# Lab 04: Customer Support Chatbot Using RAG

Production-style RAG assistant, built for OpenShift Almanac first, then adapted to
Lasvue and Pollit. Pollit answers stay neutral and source-grounded.

## Architecture

```
User question → query rewrite → retrieval → reranking → context compression
→ grounded generation → citation validation → answer → eval logging
```

## Chunking strategies compared

fixed-token, heading-aware, semantic, parent-child, table-aware, code-aware.

## Evaluation

Ragas (faithfulness, answer relevance, context precision/recall) plus hit rate@k,
MRR, citation coverage, hallucination rate, latency, cost, thumbs up/down.

## Deliverable

Chatbot embedded in OpenShift Almanac with cited answers, source viewer,
feedback buttons, and an admin eval dashboard.
