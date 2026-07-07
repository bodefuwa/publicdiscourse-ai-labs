"""Train an 8k-vocab BPE tokenizer on the cleaned corpus."""
import json
import pathlib

from tokenizers import Tokenizer
from tokenizers.models import BPE
from tokenizers.pre_tokenizers import Whitespace
from tokenizers.trainers import BpeTrainer

BASE = pathlib.Path(__file__).resolve().parents[1]


def train() -> pathlib.Path:
    corpus_jsonl = BASE / "data" / "clean" / "corpus.jsonl"
    corpus_txt = BASE / "data" / "clean" / "corpus.txt"
    with corpus_jsonl.open() as fin, corpus_txt.open("w") as fout:
        for line in fin:
            fout.write(json.loads(line)["text"] + "\n")

    tokenizer = Tokenizer(BPE(unk_token="[UNK]"))
    tokenizer.pre_tokenizer = Whitespace()
    trainer = BpeTrainer(
        vocab_size=8000,
        special_tokens=["[UNK]", "[PAD]", "[BOS]", "[EOS]"],
    )
    tokenizer.train([str(corpus_txt)], trainer)

    artifacts = BASE / "artifacts"
    artifacts.mkdir(exist_ok=True)
    out = artifacts / "tokenizer.json"
    tokenizer.save(str(out))
    return out


if __name__ == "__main__":
    print(f"saved {train()}")
