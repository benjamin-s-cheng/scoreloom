"""Timings recorded around a bot call. The limit is mine, not the model's."""


def judge_latency(elapsed_ms, limit_ms):
    return {"elapsed_ms": elapsed_ms, "limit_ms": limit_ms, "ok": elapsed_ms <= limit_ms}


def summarize_timings(samples, limit_ms):
    if not samples:
        return {"count": 0, "mean_ms": 0, "over": 0, "limit_ms": limit_ms}
    over = sum(1 for sample in samples if sample > limit_ms)
    mean = sum(samples) / float(len(samples))
    ordered = sorted(samples)
    return {
        "count": len(samples),
        "mean_ms": round(mean, 2),
        "max_ms": ordered[-1],
        "over": over,
        "limit_ms": limit_ms,
        "ok": over == 0,
    }
