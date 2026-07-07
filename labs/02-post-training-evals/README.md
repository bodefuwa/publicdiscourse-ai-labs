# Lab 02: Post-Training and Evaluation Lab

An "alignment lab" that fine-tunes a small model to answer domain questions about
OpenShift concepts, Lagos civic data, and election process FAQs. Pollit content is
strictly factual and non-persuasive: explain processes, surface sources, never
recommend candidates or ballot choices.

## Setup

```bash
pip install transformers datasets peft trl accelerate bitsandbytes
```

## Modules

1. **SFT dataset** — 100 high-quality JSONL examples (40 Almanac, 30 Lasvue, 30 Pollit)
2. **LoRA fine-tuning** — `src/train_sft.py` → `adapters/open-almanac-lora/`
3. **RLHF concepts** — verifiable rewards, toy reward model, DPO/PPO demo
4. **Evaluation** — exact match/F1, retrieval hit rate, citation accuracy, JSON validity,
   latency, cost, plus human eval (helpfulness, faithfulness, completeness, safety)

## Deliverables

- `adapters/open-almanac-lora/`, `evals/before_after_comparison.md`
- `reports/model_card.md`, `reports/eval_scorecard.md`
