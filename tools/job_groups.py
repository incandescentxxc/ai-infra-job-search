"""Conservative, group-scoped matching for the daily V7 queue."""
from hashlib import sha256
import re
import unicodedata
from urllib.parse import parse_qsl, urlencode, urlsplit


def normalized(text):
    return " ".join(unicodedata.normalize("NFC", text).casefold().split())


def application(url):
    """Keep job-selecting params and SPA fragments. Ignore common landing pages."""
    try:
        parts = urlsplit(url or "")
        host = parts.hostname
    except ValueError:
        return None
    if parts.scheme != "https" or not host or host in ("freehire.me", "www.freehire.me"):
        return None
    params = sorted((k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True)
                    if not k.lower().startswith("utm_") and k.lower() not in
                    {"gh_src", "gclid", "fbclid", "source", "ref", "referrer", "trackingid"})
    path = parts.path.rstrip("/")
    named_job = re.search(r"/(?:jobs?|positions?|careers)/[a-zA-Z]+(?:-[a-zA-Z]+)+$", path)
    if not named_job and not re.search(r"\d|[a-fA-F]{16}", path + parts.fragment) and not any(
            k.lower() in {"id", "job", "jobid", "job_id", "gh_jid", "reqid", "positionid"} and v
            for k, v in params):
        return None
    return host, path, urlencode(params), parts.fragment


def evidence(company, source, job, text):
    group = company.get("company_group", company["slug"])
    direct = source != "freehire"
    official = direct or job.get("source_type") in {"company", "ats"}
    keys = []
    if official:
        provider = source if direct else job.get("source")
        identifier = str(job.get("id") if direct else job.get("external_id") or "").lstrip(":")
        if provider in ("ashby", "greenhouse"):
            identifier = identifier.split(":")[-1]
        if provider and identifier and identifier not in {"0", "None", "null"}:
            keys.append((group, "id", provider, identifier))
    # FreeHire's application URL can be a redirect to another aggregator.
    urls = [job.get("jobUrl"), job.get("absolute_url"), job.get("apply_url"), job.get("url")]
    for url in urls if official else []:
        canonical = application(url)
        if canonical:
            keys.append((group, "url", canonical))
    text = normalized(text)
    if text:
        keys.append((group, "jd", normalized(job["title"]), sha256(text.encode()).hexdigest()))
    return keys, (direct, official, len(text))


def share_requests(groups):
    """Choose one payload per match, preserving every row for history and links."""
    rows = [item for batch in groups.values() for item in batch]
    parent = list(range(len(rows)))

    def root(i):
        while i != parent[i]:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    seen = {}
    for kind in ("id", "url", "jd"):
        for index, (_, row, _) in enumerate(rows):
            for key in row["evidence"][0]:
                if key[1] == kind:
                    other = seen.setdefault(key, index)
                    parent[root(index)] = root(other)

    best = {}
    for i, (_, row, body) in enumerate(rows):
        rank = (row["evidence"][1], row["company"], row["id"])
        leader = root(i)
        if leader not in best or rank > best[leader][0]:
            best[leader] = rank, body

    index = 0
    for batch in groups.values():
        for pos, (name, row, _) in enumerate(batch):
            rank, body = best[root(index)]
            index += 1
            row["role_id"] = sha256((rank[1] + "/" + rank[2]).encode()).hexdigest()
            batch[pos] = name, row, body
    return len(rows) - len(best)
