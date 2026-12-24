"""Legacy V1 experiments and historical replay only."""
import argparse
import fcntl
import json
import re

import screening
from screening import AI_TITLE, CACHE, ROOT, STATE

SPEC = json.loads((ROOT / "tools/jev_request.json").read_text())
LABELS = SPEC["questions"]["fit"]["criteria"]


def cohorts(companies=None):
    def payload(company, state):
        return json.dumps(dict(SPEC, state=state), ensure_ascii=False).encode()
    return screening.cohorts(companies, payload=payload)


PRODUCT_REVIEW = "核对产品工程与底层平台职责"


def review_flags(state, answer):
    flags = []
    title = state["title"]
    if answer["choice"] in {"strong_fit", "adjacent"} and (
        re.search(r"\b(full[ -]?stack|product engineer(?:ing)?)\b", title, re.I)
        or re.search(r"\bas an? (?:senior |staff )?product engineer(?:ing)?\b", state["description"], re.I)
    ):
        flags.append(PRODUCT_REVIEW)
    if answer["choice"] == "needs_review":
        flags.append("模型待复核")
    if len(state["description"]) < 800:
        flags.append("短 JD")
    if answer.get("confidence") is None or answer["confidence"] < 0.6:
        flags.append("低置信度")
    if answer["choice"] == "strong_fit" and re.search(
        r"\b(field engineer|support|operations|security|program management|customer|FDE)\b", title, re.I
    ):
        flags.append("高匹配与职能信号冲突")
    if answer["choice"] == "excluded" and AI_TITLE.search(title):
        flags.append("排除与技术标题冲突")
    return flags


def run(groups, limit, output=CACHE):
    def interpret(answers, body):
        answer = answers["fit"]
        return answer, review_flags(json.loads(body)["state"], answer)
    screening.run(groups, limit, output, interpret=interpret, version="v1")


def legacy_fit(answer, flags, review):
    luna = review["luna"] if flags and review else None
    fit = answer["choice"]
    if luna and luna["choice"] != fit:
        fit = "needs_review"
    elif flags and not luna:
        fit = "needs_review"
    elif ("短 JD" in flags or PRODUCT_REVIEW in flags) and not (luna and luna["verified"]):
        fit = "needs_review"
    return fit, luna


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", type=int, default=0, metavar="N",
                        help="Submit up to N uncached requests, alternating cohorts")
    args = parser.parse_args()
    if args.run < 0:
        parser.error("--run must be nonnegative")
    CACHE.mkdir(exist_ok=True)
    with (CACHE / "experiment.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        run(cohorts(), args.run)
