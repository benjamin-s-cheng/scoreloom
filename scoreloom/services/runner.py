from scoreloom.bot import answer
from scoreloom.config import port
from scoreloom.httputil import serve


def main():
    def health(_payload):
        return {"ok": True}

    def run(payload):
        return {"prediction": answer(payload.get("question", ""))}

    serve({("GET", "/health"): health, ("POST", "/answer"): run}, port(8401))


if __name__ == "__main__":
    main()
