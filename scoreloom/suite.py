"""Metrics, slices, and a compare between two eval runs.

token F1 lives in metrics.py. This file is the rest of the scoreboard:
precision, recall, a refusal check, citation strings, and a gate.
"""

from scoreloom.metrics import tokens


def counts(prediction, gold):
    pred = tokens(prediction)
    gold_tokens = tokens(gold)
    if not pred and not gold_tokens:
        return {"precision": 1.0, "recall": 1.0, "overlap": 0}
    pool = list(gold_tokens)
    overlap = 0
    for tok in pred:
        if tok in pool:
            overlap += 1
            pool.remove(tok)
    precision = overlap / float(len(pred)) if pred else 0.0
    recall = overlap / float(len(gold_tokens)) if gold_tokens else 0.0
    return {"precision": precision, "recall": recall, "overlap": overlap}


def mentions_all(prediction, phrases):
    missing = [phrase for phrase in phrases if phrase not in (prediction or "")]
    return {"ok": not missing, "missing": missing}


def is_refusal(prediction):
    text = (prediction or "").lower()
    cues = ("don't have", "do not have", "won't answer", "will not answer", "not in the bench")
    return any(cue in text for cue in cues)


def judge_extra(case, prediction):
    scored = counts(prediction, case.get("gold", ""))
    cites = mentions_all(prediction, case.get("must_include") or [])
    expect_refusal = bool(case.get("expect_refusal"))
    refusal_ok = is_refusal(prediction) if expect_refusal else True
    return {
        "id": case.get("id"),
        "tag": case.get("tag") or "general",
        "precision": round(scored["precision"], 3),
        "recall": round(scored["recall"], 3),
        "citations_ok": cites["ok"],
        "missing": cites["missing"],
        "refusal_ok": refusal_ok,
        "passed": cites["ok"] and refusal_ok and scored["recall"] >= float(case.get("min_recall", 0.0)),
    }


def slice_rows(rows):
    groups = {}
    for row in rows:
        bucket = groups.setdefault(row.get("tag") or "general", {"tag": row.get("tag") or "general", "passed": 0, "failed": 0})
        if row.get("passed"):
            bucket["passed"] += 1
        else:
            bucket["failed"] += 1
    return [groups[key] for key in sorted(groups)]


def compare_runs(left, right):
    """left and right are tally dicts with a cases list that includes id and passed."""
    left_rows = {row["id"]: row for row in left.get("cases") or []}
    right_rows = {row["id"]: row for row in right.get("cases") or []}
    ids = sorted(set(left_rows) | set(right_rows))
    regressed = []
    improved = []
    for case_id in ids:
        before = bool((left_rows.get(case_id) or {}).get("passed"))
        after = bool((right_rows.get(case_id) or {}).get("passed"))
        if before and not after:
            regressed.append(case_id)
        elif after and not before:
            improved.append(case_id)
    return {"regressed": regressed, "improved": improved, "unchanged": len(ids) - len(regressed) - len(improved)}


def gate(summary, max_failed):
    failed = int(summary.get("failed") or 0)
    return {"ok": failed <= max_failed, "failed": failed, "max_failed": max_failed}


def variant_answer(question, snippets):
    lowered = (question or "").lower()
    for snippet in snippets:
        if any(cue in lowered for cue in snippet.get("cues") or []):
            return snippet["answer"]
    return "I don't have that in the bench notes."
