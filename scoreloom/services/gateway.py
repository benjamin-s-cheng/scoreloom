import os

from scoreloom.config import cases_path, port
from scoreloom.httputil import get_json, post_json, serve
from scoreloom.metrics import tally
from scoreloom.runs import load_cases

RUNNER = os.environ.get("RUNNER_URL", "http://127.0.0.1:8401")
JUDGE = os.environ.get("JUDGE_URL", "http://127.0.0.1:8402")
REPORT = os.environ.get("REPORT_URL", "http://127.0.0.1:8403")


def main():
    def health(_payload):
        parts = {}
        for name, base in (("runner", RUNNER), ("judge", JUDGE), ("report", REPORT)):
            try:
                parts[name] = get_json(base + "/health", timeout=2)
            except Exception as exc:
                parts[name] = {"ok": False, "error": str(exc)}
        return {"ok": all(item.get("ok") for item in parts.values()), "parts": parts}

    def eval_all(_payload):
        rows = []
        for case in load_cases(cases_path()):
            predicted = post_json(RUNNER + "/answer", {"question": case["question"]})
            judged = post_json(JUDGE + "/judge", {"case": case, "prediction": predicted["prediction"]})
            rows.append(judged)
        summary = tally(rows)
        post_json(REPORT + "/save", summary)
        return summary

    def latest(_payload):
        return get_json(REPORT + "/latest")

    serve(
        {
            ("GET", "/health"): health,
            ("POST", "/eval"): eval_all,
            ("GET", "/latest"): latest,
        },
        port(8400),
    )


if __name__ == "__main__":
    main()
