"""Corpus cleaning: quality filtering, dedup, and train/validation split."""
import hashlib
import json
import pathlib

BASE = pathlib.Path(__file__).resolve().parents[1] / "data"


def quality_filter(text: str) -> bool:
    if len(text.split()) < 100:
        return False
    if text.count("{") > 20:
        return False
    if "cookie policy" in text.lower()[:500]:
        return False
    return True


def clean(in_path: pathlib.Path, out_path: pathlib.Path) -> int:
    seen: set[str] = set()
    kept = 0
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with in_path.open() as fin, out_path.open("w") as fout:
        for line in fin:
            record = json.loads(line)
            text = record.get("text", "")
            digest = hashlib.sha256(text.encode()).hexdigest()
            if digest in seen or not quality_filter(text):
                continue
            seen.add(digest)
            fout.write(json.dumps(record) + "\n")
            kept += 1
    return kept


if __name__ == "__main__":
    n = clean(BASE / "raw" / "manual_pages.jsonl", BASE / "clean" / "corpus.jsonl")
    print(f"kept {n} documents")
