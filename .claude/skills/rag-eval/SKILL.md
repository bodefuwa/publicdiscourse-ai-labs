---
name: rag-eval
description: Run the RAG evaluation suite (Ragas + golden questions) and report retrieval/generation scores.
---

# RAG Eval

1. Run `python labs/04-rag-support-chatbot/evals/ragas_eval.py`.
2. Report: hit rate@k, MRR, context precision/recall, faithfulness, citation coverage.
3. Compare against the last recorded scorecard; flag regressions > 2 points.
4. Write results to `reports/eval_scorecard.md`.
