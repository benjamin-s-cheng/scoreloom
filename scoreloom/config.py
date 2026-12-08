import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def cases_path():
    return os.environ.get("SCORELOOM_CASES", os.path.join(ROOT, "data", "cases.json"))


def db_path():
    return os.environ.get("SCORELOOM_DB", os.path.join(ROOT, "var", "runs.sqlite"))


def port(default):
    return int(os.environ.get("PORT", str(default)))
