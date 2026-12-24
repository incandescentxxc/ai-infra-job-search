"""Daily two-question classifier. Job inputs never contain human decisions."""
import json
import re
from html import unescape
from phase2 import ROOT

SPEC = json.loads((ROOT / "tools/jev_v7.json").read_text())
TYPES = json.loads((ROOT / "company-tracker/company_types.json").read_text())
DECISIONS = {
    ("yes", "yes"): "strong_fit",
    ("no", "yes"): "adjacent",
    ("no", "no"): "excluded",
    ("yes", "no"): "needs_review",
}


def decision(answers):
    pair = tuple(answers[key]["choice"] for key in ("strong", "relevant"))
    if pair not in DECISIONS:
        raise ValueError("Invalid V7 choices")
    return DECISIONS[pair]


def payload(company, state):
    data = dict(state, company=company["name"], company_type=company.get("company_type", "unknown"))
    return json.dumps(dict(SPEC, state=data), ensure_ascii=False).encode()


def assess(slug, name, jobs, previous="unknown"):
    """Keep curated/confirmed types. Only trust explicit employer descriptions."""
    if slug in TYPES:
        return TYPES[slug]
    if previous in ("general_technology", "ai_infrastructure"):
        return previous
    if not name.strip():
        return "unknown"
    subject = re.escape(name.strip())
    pattern = re.compile(
        rf"(?:^|[.!?] |about us |about {subject} ){subject} "
        r"(?:is |builds |provides |operates |offers |develops )"
        r"(?:(?:a|an|the|leading|global|specialized|managed|high-performance|cloud-native) )*"
        r"(gpu cloud|ai infrastructure|inference platform|model serving platform|"
        r"ai compute platform|enterprise software|cybersecurity|e-commerce|financial services)\b",
        re.I)
    for job in jobs:
        text = job.get("descriptionPlain") or job.get("description") or job.get("content") or ""
        intro = " ".join(re.sub("<[^>]+>", " ", unescape(text[:6000])).split())[:1200]
        match = pattern.search(intro)
        if match:
            if match[1].lower() in {"enterprise software","cybersecurity","e-commerce","financial services"}:
                return "general_technology"
            return "ai_infrastructure"
    return "unknown"
