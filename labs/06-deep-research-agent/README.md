# Lab 06: Deep Research Agent

Multi-step research workflow using reasoning models: plan → search broadly → read top
sources → extract claims → search for missing perspectives → verify → write report →
citation audit → save. Hidden chain-of-thought is never exposed; the product shows a
reasoning summary, research plan, sources inspected, claim verification table, and
uncertainty notes.

## Report structure

Executive summary, key findings, evidence table, timeline, disagreements among
sources, open questions, recommended next research steps.

## Output schema

```json
{
  "topic": "...",
  "summary": "...",
  "findings": [{"claim": "...", "evidence": ["source-1"], "confidence": "high"}],
  "risks": [],
  "open_questions": [],
  "sources": []
}
```
