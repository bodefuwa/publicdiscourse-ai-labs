"""Eval harness: exact match, F1, task-specific checks, scorecard output."""


def exact_match(prediction: str, reference: str) -> float:
    return float(prediction.strip().lower() == reference.strip().lower())


# TODO: add F1, citation accuracy, JSON validity, latency/cost logging;
# write results to reports/eval_scorecard.md
