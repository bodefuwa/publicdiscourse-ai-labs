"""Manual crawler: extract clean text from a small list of safe URLs."""
import json
import pathlib

import requests
import trafilatura

RAW_DIR = pathlib.Path(__file__).resolve().parents[1] / "data" / "raw"


def crawl(urls: list[str], out_name: str = "manual_pages.jsonl") -> pathlib.Path:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    out_path = RAW_DIR / out_name
    with out_path.open("w") as f:
        for url in urls:
            resp = requests.get(url, timeout=30)
            text = trafilatura.extract(resp.text) or ""
            if text.strip():
                f.write(json.dumps({"url": url, "text": text}) + "\n")
    return out_path


if __name__ == "__main__":
    import sys

    crawl(sys.argv[1:])
