"""What the prediction has that the gold does not, and the other way around."""

import hashlib
import json

from scoreloom.metrics import tokens


def token_diff(prediction, gold):
    pred = tokens(prediction)
    gold_tokens = tokens(gold)
    pred_counts = {}
    gold_counts = {}
    for tok in pred:
        pred_counts[tok] = pred_counts.get(tok, 0) + 1
    for tok in gold_tokens:
        gold_counts[tok] = gold_counts.get(tok, 0) + 1
    missing = []
    extra = []
    for tok, count in gold_counts.items():
        have = pred_counts.get(tok, 0)
        if have < count:
            missing.extend([tok] * (count - have))
    for tok, count in pred_counts.items():
        have = gold_counts.get(tok, 0)
        if count > have:
            extra.extend([tok] * (count - have))
    return {"missing": missing, "extra": extra}


def cases_digest(cases):
    payload = json.dumps(cases, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def same_cases(left, right):
    return cases_digest(left) == cases_digest(right)
