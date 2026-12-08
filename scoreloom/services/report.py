from scoreloom.config import db_path, port
from scoreloom.httputil import serve
from scoreloom.runs import RunLog

LOG = RunLog(db_path())


def main():
    def health(_payload):
        return {"ok": True}

    def save(payload):
        LOG.add(payload)
        return {"ok": True}

    def latest(_payload):
        found = LOG.latest()
        return found or {"passed": 0, "failed": 0, "cases": []}

    serve(
        {
            ("GET", "/health"): health,
            ("POST", "/save"): save,
            ("GET", "/latest"): latest,
        },
        port(8403),
    )


if __name__ == "__main__":
    main()
