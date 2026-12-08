"""Score thresholds and whether a case would pass."""

ROWS = (
    ("curves-01", "0.30", "loose"),
    ("curves-02", "0.45", "default"),
    ("curves-03", "0.60", "strict"),
    ("curves-04", "0.80", "very strict"),
    ("curves-05", "0.30", "loose"),
    ("curves-06", "0.45", "default"),
    ("curves-07", "0.60", "strict"),
    ("curves-08", "0.80", "very strict"),
    ("curves-09", "0.30", "loose"),
    ("curves-10", "0.45", "default"),
    ("curves-11", "0.60", "strict"),
    ("curves-12", "0.80", "very strict"),
    ("curves-13", "0.30", "loose"),
    ("curves-14", "0.45", "default"),
    ("curves-15", "0.60", "strict"),
    ("curves-16", "0.80", "very strict"),
    ("curves-17", "0.30", "loose"),
    ("curves-18", "0.45", "default"),
    ("curves-19", "0.60", "strict"),
    ("curves-20", "0.80", "very strict"),
    ("curves-21", "0.30", "loose"),
    ("curves-22", "0.45", "default"),
    ("curves-23", "0.60", "strict"),
    ("curves-24", "0.80", "very strict"),
    ("curves-25", "0.30", "loose"),
    ("curves-26", "0.45", "default"),
    ("curves-27", "0.60", "strict"),
    ("curves-28", "0.80", "very strict"),
    ("curves-29", "0.30", "loose"),
    ("curves-30", "0.45", "default"),
    ("curves-31", "0.60", "strict"),
    ("curves-32", "0.80", "very strict"),
    ("curves-33", "0.30", "loose"),
    ("curves-34", "0.45", "default"),
    ("curves-35", "0.60", "strict"),
    ("curves-36", "0.80", "very strict"),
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
    return 'curves'
