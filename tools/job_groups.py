"""Conservative, group-scoped matching for the daily V7 queue."""
from collections import defaultdict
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


def title_key(title):
    # Only expand optional trailing acronyms whose letters match the team name.
    suffix = re.search(r"\s+\(([A-Z]{2,10})\)\s*$", title)
    if suffix:
        prefix = title[:suffix.start()]
        initials = "".join(w if w.isupper() else w[0] for w in re.findall("[A-Za-z]+", prefix)
                           if w.lower() not in {"for", "the", "of", "and"})
        if initials.upper().endswith(suffix[1]):
            title = prefix
    return " ".join(re.findall(r"[\w+#]+", normalized(title)))


def phrases(text):
    # Ignore recognizable wrappers, retaining requirements, technical terms and levels.
    start = re.search(r"\b(?:about the role|what you.ll do|key responsibilities|the opportunity)\b", text)
    if start and start.start() < len(text) * .4:
        text = text[start.start():]
    end = re.search(r"\b(?:generally, our compensation|compensation and benefits|"
                    r"we are an equal opportunity employer|equal employment opportunity)\b", text)
    if end:
        text = text[:end.start()]
    words = re.findall(r"[\w+#]+", text)
    return set(zip(*(words[i:] for i in range(5))))


def similar(a, b):
    # Short blurbs, identical boilerplate or one truncated paragraph are insufficient.
    if min(len(a), len(b)) < 120:
        return False
    shared = len(a & b)
    return shared >= .92 * min(len(a), len(b)) and shared >= .80 * max(len(a), len(b))


def link_reposts(rows, root, parent):
    buckets = defaultdict(list)
    official = set()
    for i, (_, row, _) in enumerate(rows):
        _, rank, (group, title, provider, text) = row["evidence"]
        if rank[1]:
            official.add(root(i))
        if title and text:
            buckets[group, title].append((i, provider, text))
    # Decide on the original clusters. Never chain A~B and B~C into A~C.
    matches = defaultdict(set)
    for candidates in buckets.values():
        if len({item[1] for item in candidates}) < 2:
            continue
        sets = {}
        for k, (i, provider, text) in enumerate(candidates):
            for j, other, other_text in candidates[:k]:
                a, b = root(i), root(j)
                if a == b or provider == other or (a in official and b in official):
                    continue
                if i not in sets:
                    sets[i] = phrases(text)
                if j not in sets:
                    sets[j] = phrases(other_text)
                if similar(sets[i], sets[j]):
                    matches[a].add(b)
                    matches[b].add(a)
    for a, options in matches.items():
        if a in official:
            continue
        anchors = options & official
        if len(anchors) == 1:
            parent[a] = next(iter(anchors))
        elif not anchors and len(options) == 1:
            b = next(iter(options))
            if len(matches[b]) == 1 and a > b:
                parent[a] = b


def evidence(company, source, job, text):
    group = company.get("company_group", company["slug"])
    direct = source != "freehire"
    official = direct or job.get("source_type") in {"company", "ats"}
    keys = []
    if official:
        provider = source if direct else job.get("source")
        identifier = str(job.get("id") if direct else job.get("external_id") or "").lstrip(":")
        if provider in ("ashby", "greenhouse") or (provider == "eightfold" and group == "netflix"):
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
    provider = source if direct else job.get("source") or "unknown"
    return keys, (direct, official, len(text)), (group, title_key(job["title"]), provider, text)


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

    link_reposts(rows, root, parent)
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
            row["primary_source"] = (row["company"], row["id"]) == rank[1:]
            row["role_id"] = sha256((rank[1] + "/" + rank[2]).encode()).hexdigest()
            batch[pos] = name, row, body
    return len(rows) - len(best)
