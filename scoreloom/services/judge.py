from scoreloom.config import port
from scoreloom.httputil import serve
from scoreloom.metrics import judge_case


def main():
    def health(_payload):
        return {"ok": True}

    def judge(payload):
        return judge_case(payload.get("case") or {}, payload.get("prediction", ""))

    serve({("GET", "/health"): health, ("POST", "/judge"): judge}, port(8402))


if __name__ == "__main__":
    main()
