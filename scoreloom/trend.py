"""Read the run log as a trend instead of one number."""

from scoreloom.runs import RunLog


def trend(log, limit=10):
    # RunLog stores payload json. Pull the last rows directly.
    with log._lock:
        rows = log.conn.execute(
            "SELECT id, created_at, passed, failed FROM runs ORDER BY id DESC LIMIT ?",
            (limit,),
        ).fetchall()
    points = [
        {"id": row[0], "created_at": row[1], "passed": row[2], "failed": row[3]}
        for row in rows
    ]
    points.reverse()
    deltas = []
    previous = None
    for point in points:
        if previous is not None:
            deltas.append(point["failed"] - previous["failed"])
        previous = point
    return {"points": points, "failed_deltas": deltas}


def latest_failure_ids(summary):
    return [row["id"] for row in summary.get("cases") or [] if not row.get("passed")]
