from scoreloom.bot import answer
from scoreloom.config import cases_path
from scoreloom.metrics import judge_case, tally
from scoreloom.runs import RunLog, load_cases
from scoreloom.config import db_path


def evaluate(cases=None, predict=None):
    cases = cases if cases is not None else load_cases(cases_path())
    predict = predict or answer
    rows = [judge_case(case, predict(case["question"])) for case in cases]
    return tally(rows)


def evaluate_and_store(log=None):
    summary = evaluate()
    log = log or RunLog(db_path())
    log.add(summary)
    return summary
