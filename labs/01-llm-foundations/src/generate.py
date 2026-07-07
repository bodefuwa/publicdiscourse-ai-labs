"""Decoding strategies: greedy, temperature, top-k, top-p (beam search TODO)."""
import torch
import torch.nn.functional as F


@torch.no_grad()
def generate(model, idx: torch.Tensor, max_new_tokens: int = 50,
             temperature: float = 1.0, top_k: int | None = None,
             top_p: float | None = None) -> torch.Tensor:
    model.eval()
    for _ in range(max_new_tokens):
        logits = model(idx)[:, -1, :] / max(temperature, 1e-6)
        if top_k is not None:
            kth = torch.topk(logits, top_k).values[:, -1, None]
            logits[logits < kth] = -float("inf")
        if top_p is not None:
            sorted_logits, sorted_idx = torch.sort(logits, descending=True)
            cumprobs = torch.cumsum(F.softmax(sorted_logits, dim=-1), dim=-1)
            remove = cumprobs - F.softmax(sorted_logits, dim=-1) > top_p
            sorted_logits[remove] = -float("inf")
            logits = sorted_logits.scatter(1, sorted_idx, sorted_logits)
        probs = F.softmax(logits, dim=-1)
        next_tok = (
            probs.argmax(dim=-1, keepdim=True)
            if temperature == 0
            else torch.multinomial(probs, 1)
        )
        idx = torch.cat([idx, next_tok], dim=1)
    return idx
