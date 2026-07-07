---
name: rag-eval
description: Run the retrieval/citation evaluation suite (Ragas + golden questions) and report scores.
---

# RAG Eval

1. Run the eval suite for the target lab (e.g. `python labs/05-ask-the-web-agent/evals/citation_eval.py`).
2. Report: hit rate@k, MRR, context precision/recall, faithfulness, citation coverage.
3. Compare against the last recorded scorecard; flag regressions > 2 points.
4. Write results to `reports/eval_scorecard.md`.
