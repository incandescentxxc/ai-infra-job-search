"""Classify the union of engineering and AI infrastructure candidates. Offline unless --run is set."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import fcntl
import hashlib
import html
import json
import os
import re
import sqlite3
import time
from urllib.error import HTTPError
from urllib.request import Request, urlopen

import v7
from phase2 import CATALOG, DATABASE, ROOT, STATE
from phase2_replay import OTHER_FUNCTION, route

ENDPOINT = "https://api.typesafe.ai/v1/systemone"
SPEC = json.loads((ROOT / "tools/jev_request.json").read_text())
LABELS = SPEC["questions"]["fit"]["criteria"]
CACHE = STATE / "jev"
PRICE = 0.042 / 1_000_000


def read_key():
    key = os.environ.get("TYPESAFE_API_KEY") or os.environ.get("JEV_API_KEY")
    if key:
        return key.strip()
    path = ROOT / ".env.local"
    if path.exists():
        for line in path.read_text().splitlines():
            name, _, value = line.partition("=")
            if name.strip() == "TYPESAFE_API_KEY":
                return value.strip().strip("'\"")
    return ""


AI_TITLE = re.compile(
    r"\b(inference|model serving|distributed training|training infrastructure|"
    r"ML infrastructure|ML platform|ML systems|AI infrastructure|AI platform|GPU|CUDA|"
    r"ML compiler|AI compiler|LLM systems|HPC|accelerated computing|AI networking|"
    r"machine learning platform)\b", re.I,
)
ENGINEERING_TITLE = re.compile(
    r"\b(engineer\w*|developer|scientist|architect|MTS|technical staff|software|systems|"
    r"researcher|programmer|platform|compute)\b", re.I,
)
AI_DESCRIPTION = re.compile(
    r"\b(vllm|sglang|tensorrt|nccl|rocm|deepspeed|fsdp|megatron[- ]lm|model serving|"
    r"distributed training|inference (?:engine|platform|infrastructure|optimization|"
    r"runtime|server|serving)|training (?:cluster|infrastructure|platform)|gpu (?:cluster|"
    r"kernel|scheduling|orchestration|networking|infrastructure)|cuda kernels?|"
    r"ml infrastructure|model parallelism|tensor parallelism|kv cache)\b", re.I,
)



def cohorts(companies=None, *, use_v7=False):
    if companies is None:
        companies = json.loads(CATALOG.read_text())
    groups = {"priority": [], "extra": [], "small": []}
    with sqlite3.connect(DATABASE.as_uri() + "?mode=ro", uri=True) as db:
        db.row_factory = sqlite3.Row
        for company in sorted(companies, key=lambda c: c["name"]):
            name, slug = company["name"], company["slug"]
            snapshot = json.loads((STATE / (slug + ".json")).read_text())
            docs = {str(j.get("id") or j.get("public_slug")): j for j in snapshot["jobs"]}
            for row in db.execute("SELECT * FROM jobs WHERE company=? AND stage='keep' ORDER BY id", (slug,)):
                title = row["title"]
                departments = json.loads(row["departments"])
                if OTHER_FUNCTION.search(title):
                    continue
                job = docs[row["id"]]
                raw = job.get("descriptionPlain") or job.get("description") or job.get("content") or ""
                text = " ".join(re.sub("<[^>]+>", " ", html.unescape(raw)).split())
                if not text:
                    raise ValueError(f"Empty description: {slug} {row['id']}")
                engineering = route(title, departments) != "defer"
                group = "small"
                if company.get("large_company"):
                    targeted = AI_TITLE.search(title) or (
                        ENGINEERING_TITLE.search(title) and AI_DESCRIPTION.search(text)
                    )
                    group = "priority" if targeted else "extra"
                if not engineering and group != "priority":
                    continue
                state = dict(title=title, department=departments, description=text)
                body = (v7.payload(company, state) if use_v7 else
                        json.dumps(dict(SPEC, state=state), ensure_ascii=False).encode())
                groups[group].append((name, row, body))
    return groups


def classify(body, key):
    req = Request(ENDPOINT, data=body, headers={
        "Authorization": "Bearer " + key, "Content-Type": "application/json"})
    for attempt in range(4):
        try:
            with urlopen(req, timeout=45) as response:
                result = json.load(response)
            if "strong" in json.loads(body)["questions"]:
                v7.decision(result["answers"])
            elif result["answers"]["fit"]["choice"] not in LABELS:
                raise ValueError("Unexpected Jev choice")
            if not isinstance(result["usage"]["input_tokens"], int):
                raise ValueError("Unexpected Jev response")
            return result
        except HTTPError as error:
            if error.code not in (429, 500, 502, 503, 504) or attempt == 3:
                raise SystemExit(f"Jev HTTP {error.code}. Successful responses are cached.") from None
            wait = error.headers.get("Retry-After", "")
            time.sleep(int(wait) if wait.isdigit() else 2 ** attempt)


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
    key = read_key()
    if limit and not key:
        raise SystemExit("Set TYPESAFE_API_KEY in .env.local")
    pending = {}
    for group, records in groups.items():
        print(group, len(records), "jobs")
        for index, (name, row, body) in enumerate(records):
            path = CACHE / (hashlib.sha256(body).hexdigest() + ".json")
            if not path.exists():
                pending.setdefault(path, (index, body))
    print(len(pending), "unique requests pending")
    def submit(item):
        path, (_, body) = item
        result = classify(body, key)
        temp = path.with_suffix(".tmp")
        temp.write_text(json.dumps(result))
        temp.replace(path)
        time.sleep(0.45)

    queue = sorted(pending.items(), key=lambda item: item[1][0])[:limit]
    with ThreadPoolExecutor(max_workers=6) as pool:
        for start in range(0, len(queue), 30):
            batch = queue[start:start + 30]
            list(pool.map(submit, batch))
            print(f"Completed {start + len(batch)}/{len(queue)}", flush=True)

    report = ["# Jev 全量精筛实验", "", "按标准价估算，复用相同请求的结果。Strong Fit 为模型判断，准确率需人工复核。", "",
              "| 组别 | 已判 / 总数 | Strong Fit | Adjacent | Excluded | 待复核 | 输入 Token | 估算美元 |",
              "|---|---:|---:|---:|---:|---:|---:|---:|"]
    billed = set()
    review = []
    for group, records in groups.items():
        counts = Counter()
        tokens = 0
        for name, row, body in records:
            path = CACHE / (hashlib.sha256(body).hexdigest() + ".json")
            if not path.exists():
                continue
            result = json.loads(path.read_text())
            dual = "strong" in result["answers"]
            if dual:
                answer = {"choice": v7.decision(result["answers"])}
                flags = ["V7 分类冲突"] if answer["choice"] == "needs_review" else []
            else:
                answer = result["answers"]["fit"]
                flags = review_flags(json.loads(body)["state"], answer)
            choice = answer["choice"]
            counts[choice] += 1
            if path not in billed:
                tokens += result["usage"]["input_tokens"]
                billed.add(path)
            review.append(dict(version="v7" if dual else "v1", group=group, company=name, id=row["id"], title=row["title"],
                               url=row["url"], answer=answer, review_flags=flags, manual_label=None))
        report.append(f"| {group} | {sum(counts.values())}/{len(records)} | {counts['strong_fit']} | "
                      f"{counts['adjacent']} | {counts['excluded']} | {counts['needs_review']} | "
                      f"{tokens} | {tokens * PRICE:.6f} |")
    if review:
        (output / "predictions.json").write_text(json.dumps(review, indent=2, ensure_ascii=False))
        (output / "summary.md").write_text("\n".join(report) + "\n")
        print("\n".join(report))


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
