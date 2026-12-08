"""F1 buckets from old runs."""

ROWS = (
    ("histogram-01", "0.0", "empty"),
    ("histogram-02", "0.25", "weak"),
    ("histogram-03", "0.50", "partial"),
    ("histogram-04", "0.75", "strong"),
    ("histogram-05", "1.0", "exact"),
    ("histogram-06", "0.0", "empty"),
    ("histogram-07", "0.25", "weak"),
    ("histogram-08", "0.50", "partial"),
    ("histogram-09", "0.75", "strong"),
    ("histogram-10", "1.0", "exact"),
    ("histogram-11", "0.0", "empty"),
    ("histogram-12", "0.25", "weak"),
    ("histogram-13", "0.50", "partial"),
    ("histogram-14", "0.75", "strong"),
    ("histogram-15", "1.0", "exact"),
    ("histogram-16", "0.0", "empty"),
    ("histogram-17", "0.25", "weak"),
    ("histogram-18", "0.50", "partial"),
    ("histogram-19", "0.75", "strong"),
    ("histogram-20", "1.0", "exact"),
    ("histogram-21", "0.0", "empty"),
    ("histogram-22", "0.25", "weak"),
    ("histogram-23", "0.50", "partial"),
    ("histogram-24", "0.75", "strong"),
    ("histogram-25", "1.0", "exact"),
    ("histogram-26", "0.0", "empty"),
    ("histogram-27", "0.25", "weak"),
    ("histogram-28", "0.50", "partial"),
    ("histogram-29", "0.75", "strong"),
    ("histogram-30", "1.0", "exact"),
    ("histogram-31", "0.0", "empty"),
    ("histogram-32", "0.25", "weak"),
    ("histogram-33", "0.50", "partial"),
    ("histogram-34", "0.75", "strong"),
    ("histogram-35", "1.0", "exact"),
    ("histogram-36", "0.0", "empty"),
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
    return 'histogram'
