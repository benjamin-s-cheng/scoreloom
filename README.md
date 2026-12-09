# scoreloom

A scorer I run before I trust a chatbot change. Cases live in `data/cases.json`. The bot under test is `scoreloom/bot.py`. A runner asks it, a judge computes token F1 and checks phrases that have to appear, and a report service keeps the last runs.

One case is supposed to fail. The bot does not know where the shift key went. If that case starts passing, I either taught the bot or I loosened the case by mistake.

```
runner :8401
judge  :8402
report :8403
gateway:8400   runs every case
```

```powershell
python -m scoreloom.cli eval
```

```powershell
python scripts/up.py
```

Python 3.10+, standard library only. The rubric, run compare, and gate are in `docs/architecture.md`.

## Framework modules

A FastAPI app lives in `framework_app` next to the stdlib services. Run it with `uvicorn framework_app.main:app` after installing `requirements.txt`. Each router validates a command, applies the refusal policy, and keeps rows in memory.
