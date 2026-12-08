import re

WORD = re.compile(r"[a-z0-9']+")
STOP = {"the", "a", "an", "was", "on", "in", "of", "source"}


def tokens(text):
    return [tok for tok in WORD.findall((text or "").lower()) if tok not in STOP]


def token_f1(prediction, gold):
    pred = tokens(prediction)
    gold_tokens = tokens(gold)
    if not pred or not gold_tokens:
        return 0.0
    pool = list(gold_tokens)
    common = 0
    for tok in pred:
        if tok in pool:
            common += 1
            pool.remove(tok)
    precision = common / float(len(pred))
    recall = common / float(len(gold_tokens))
    if precision + recall == 0:
        return 0.0
    return 2 * precision * recall / (precision + recall)


def judge_case(case, prediction):
    score = token_f1(prediction, case.get("gold", ""))
    missing = [phrase for phrase in case.get("must_include", []) if phrase not in (prediction or "")]
    min_f1 = float(case.get("min_f1", 0.3))
    passed = score >= min_f1 and not missing
    return {
        "id": case.get("id"),
        "question": case.get("question"),
        "prediction": prediction,
        "f1": round(score, 3),
        "missing": missing,
        "passed": passed,
    }


def tally(rows):
    passed = sum(1 for row in rows if row.get("passed"))
    return {"passed": passed, "failed": len(rows) - passed, "cases": rows}
