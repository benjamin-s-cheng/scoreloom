"""A written rubric. F1 is one column. The note next to a failure is the useful part."""

CRITERIA = (
    {
        "id": "recall",
        "weight": 0.4,
        "text": "The gold facts show up. A paraphrase can pass the token score and still miss a date.",
    },
    {
        "id": "citations",
        "weight": 0.4,
        "text": "Phrases in must_include are not optional. A right-sounding sentence without the file name fails.",
    },
    {
        "id": "refusal",
        "weight": 0.2,
        "text": "If the case expects a refusal, a confident answer is worse than a short one.",
    },
)


def explain(row):
    notes = []
    if row.get("missing"):
        notes.append("missing " + ", ".join(row["missing"]))
    if row.get("refusal_ok") is False:
        notes.append("expected a refusal")
    if float(row.get("recall") or 0) < 0.34 and not notes:
        notes.append("low recall %.3f" % float(row.get("recall") or 0))
    if row.get("passed") and not notes:
        notes.append("ok")
    return "; ".join(notes) if notes else "see the numbers"


def weighted(row):
    recall = float(row.get("recall") or 0)
    cites = 1.0 if row.get("citations_ok") else 0.0
    refusal = 1.0 if row.get("refusal_ok", True) else 0.0
    score = (0.4 * recall) + (0.4 * cites) + (0.2 * refusal)
    return round(score, 3)


def rubric_table(rows):
    explained = []
    for row in rows:
        explained.append(
            {
                "id": row.get("id"),
                "score": weighted(row),
                "note": explain(row),
                "passed": bool(row.get("passed")),
            }
        )
    explained.sort(key=lambda item: item["score"])
    return explained
