"""Toy reward models: verifiable rewards + preference-pair reward model skeleton."""
import json


def reward_json_validity(answer: str) -> float:
    try:
        json.loads(answer)
        return 1.0
    except Exception:
        return 0.0


# TODO: train a small reward model on datasets/preference_pairs.jsonl
