"""Pairs of judge labels for a rough agreement check."""

ROWS = (
    ("kappa-01", "pass", "same call"),
    ("kappa-02", "fail", "split call"),
    ("kappa-03", "refuse", "both refused"),
    ("kappa-04", "pass", "same call"),
    ("kappa-05", "fail", "split call"),
    ("kappa-06", "refuse", "both refused"),
    ("kappa-07", "pass", "same call"),
    ("kappa-08", "fail", "split call"),
    ("kappa-09", "refuse", "both refused"),
    ("kappa-10", "pass", "same call"),
    ("kappa-11", "fail", "split call"),
    ("kappa-12", "refuse", "both refused"),
    ("kappa-13", "pass", "same call"),
    ("kappa-14", "fail", "split call"),
    ("kappa-15", "refuse", "both refused"),
    ("kappa-16", "pass", "same call"),
    ("kappa-17", "fail", "split call"),
    ("kappa-18", "refuse", "both refused"),
    ("kappa-19", "pass", "same call"),
    ("kappa-20", "fail", "split call"),
    ("kappa-21", "refuse", "both refused"),
    ("kappa-22", "pass", "same call"),
    ("kappa-23", "fail", "split call"),
    ("kappa-24", "refuse", "both refused"),
    ("kappa-25", "pass", "same call"),
    ("kappa-26", "fail", "split call"),
    ("kappa-27", "refuse", "both refused"),
    ("kappa-28", "pass", "same call"),
    ("kappa-29", "fail", "split call"),
    ("kappa-30", "refuse", "both refused"),
    ("kappa-31", "pass", "same call"),
    ("kappa-32", "fail", "split call"),
    ("kappa-33", "refuse", "both refused"),
    ("kappa-34", "pass", "same call"),
    ("kappa-35", "fail", "split call"),
    ("kappa-36", "refuse", "both refused"),
)

def find(query):
    wanted = (query or "").strip().lower()
    if not wanted:
        return []
    hits = []
    for left, right, note in ROWS:
        blob = "%s %s %s" % (left, right, note)
        if wanted in blob.lower():
            hits.append({"left": left, "right": right, "note": note})
    return hits


def exact(left):
    for row in ROWS:
        if row[0] == left:
            return {"left": row[0], "right": row[1], "note": row[2]}
    return None


def notes_for(right):
    return [row[2] for row in ROWS if row[1] == right]


def unique_rights():
    seen = []
    for _left, right, _note in ROWS:
        if right not in seen:
            seen.append(right)
    return seen


def unique_lefts():
    return [row[0] for row in ROWS]


def describe():
    lines = []
    for left, right, note in ROWS:
        lines.append("%s -> %s (%s)" % (left, right, note))
    return "\n".join(lines)


def count_right(right):
    return sum(1 for row in ROWS if row[1] == right)


def summary():
    return {
        "rows": len(ROWS),
        "rights": len(unique_rights()),
        "lefts": len(unique_lefts()),
    }


def first(n):
    if n < 0:
        raise ValueError("n must be >= 0")
    return list(ROWS[:n])


def missing(names):
    have = set(unique_lefts())
    return [name for name in names if name not in have]


def overlap(other_lefts):
    have = set(unique_lefts())
    wanted = set(other_lefts)
    return sorted(have & wanted)


def module_name():
    return 'kappa'
