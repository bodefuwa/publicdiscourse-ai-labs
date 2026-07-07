# Lab 01: LLM Foundations Playground

From data to mini-GPT: crawl a small corpus, clean and deduplicate it, train a BPE
tokenizer, train a tiny Transformer, and compare decoding strategies (greedy, beam,
top-k, top-p) with visualizations of tokenization, attention maps, and loss curves.

## Setup

```bash
pip install trafilatura requests beautifulsoup4 playwright tokenizers torch streamlit
playwright install
```

## Pipeline

1. `src/crawler.py` — extract clean text from 5–10 safe URLs (plus a tiny Common Crawl WET sample)
2. `src/cleaner.py` — RefinedWeb/Dolma/FineWeb-style filtering and dedup
3. `src/tokenizer_train.py` — train an 8k-vocab BPE tokenizer
4. `src/mini_gpt.py` — tiny GPT-style causal LM in PyTorch (for learning mechanics, not production)
5. `src/generate.py` — greedy / beam / temperature / top-k / top-p decoding
6. `app/streamlit_app.py` — interactive comparison UI

## Deliverables

- `data/raw/manual_pages.jsonl`, `data/raw/common_crawl_sample.jsonl`
- `data/clean/corpus.jsonl`, `reports/data_quality_report.md`
- `artifacts/tokenizer.json`
