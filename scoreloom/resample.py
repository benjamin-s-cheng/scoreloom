"""Resample a run so one lucky case does not look like a trend."""

import random


def resample(rows, draws=40, seed=1):
    if not rows:
        return {"mean_failed": 0.0, "low": 0.0, "high": 0.0, "draws": 0}
    rng = random.Random(seed)
    rates = []
    for _ in range(draws):
        sample = [rng.choice(rows) for _ in rows]
        failed = sum(1 for row in sample if not row.get("passed"))
        rates.append(failed / float(len(sample)))
    rates.sort()
    low_index = max(0, int(0.1 * len(rates)) - 1)
    high_index = min(len(rates) - 1, int(0.9 * len(rates)))
    mean = sum(rates) / float(len(rates))
    return {
        "mean_failed": round(mean, 3),
        "low": round(rates[low_index], 3),
        "high": round(rates[high_index], 3),
        "draws": draws,
    }


def by_tag(rows):
    table = {}
    for row in rows:
        tag = row.get("tag") or "general"
        bucket = table.setdefault(tag, {"tag": tag, "passed": 0, "failed": 0})
        if row.get("passed"):
            bucket["passed"] += 1
        else:
            bucket["failed"] += 1
    return [table[key] for key in sorted(table)]


def blame(cases, predict):
    """Which case ids fail under this predict function."""
    failed = []
    for case in cases:
        prediction = predict(case["question"])
        missing = [phrase for phrase in case.get("must_include") or [] if phrase not in prediction]
        if missing:
            failed.append(case.get("id"))
    return failed
