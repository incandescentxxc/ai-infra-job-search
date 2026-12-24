"""Local-only blind annotation of published review candidates. No model requests."""
from argparse import ArgumentParser
from collections import Counter
from datetime import datetime, timezone
from hashlib import sha256
from html import unescape
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from contextlib import closing
from threading import Lock
import fcntl
import json
from pathlib import Path
import re
import sqlite3

from feed import OUTPUT, STATE, fingerprint

HOME = STATE / "review"
LABELS = ("strong_fit", "adjacent", "excluded")
REASONS = ("直接建设", "通用平台", "混合职责", "客户交付", "运维为主", "信息不足", "其他", "")


def clean(raw):
    if raw.get("descriptionPlain"):
        return raw["descriptionPlain"].strip()
    value = raw.get("content") or raw.get("description") or ""
    if "&lt;" in value and "<" not in value:
        value = unescape(value)
    value = re.sub(r"<(script|style)\b[^>]*>.*?</\1>", "", value, flags=re.I | re.S)
    value = re.sub(r"<(?:br|/p|/div|/h[1-6]|/li)\b[^>]*>", "\n", value, flags=re.I)
    value = re.sub(r"<li\b[^>]*>", "• ", value, flags=re.I)
    value = unescape(re.sub(r"</?[a-zA-Z][^>]*>", "", value))
    return re.sub(r"\n\s*\n+", "\n\n", value).strip()


def split_for(jd):
    # Keep copies of identical text together even across source IDs.
    canonical = " ".join(jd.lower().split())
    return "test" if int(sha256(canonical.encode()).hexdigest(), 16) % 5 == 0 else "dev"


def prepare(feed_path, target):
    with (target.parent/"sync.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        _prepare(feed_path, target)


def _prepare(feed_path, target):
    feed = json.loads(feed_path.read_text())
    companies = {c["slug"]: c["name"] for c in feed["companies"]}
    rows = {row["id"]: row for row in read_rows(target)} if target.exists() else {}
    missing = 0
    for slug, company in companies.items():
        jobs = [j for j in feed["jobs"] if j["company"] == slug and j["status"] == "open"
                and j["fit"] == "needs_review" and j["signature"] not in rows]
        if not jobs:
            continue
        path = STATE / (slug + ".json")
        snapshot = json.loads(path.read_text()) if path.exists() else {"jobs": []}
        raw_by_key = {}
        for job in snapshot["jobs"]:
            desc = job.get("descriptionPlain") or job.get("content") or job.get("description") or ""
            raw_by_key[fingerprint(slug, job["title"], desc)] = job
        for j in jobs:
            key = j["signature"]
            jd = clean(raw_by_key.get(key, {}))
            if not jd:
                missing += 1
                continue
            rows.setdefault(key, dict(id=key, company=company, title=j["title"], jd=jd,
                                      departments=j["departments"], url=j["url"], source_id=j["id"],
                                      snapshot=feed["updated"], split=split_for(jd),
                                      jev=j["jev"], luna=j["luna"], flags=j["flags"]))
    tmp = target.with_suffix(".tmp")
    tmp.write_text("".join(json.dumps(row, ensure_ascii=False)+"\n" for row in rows.values()))
    tmp.replace(target)
    print(len(rows), "candidates", Counter(r["split"] for r in rows.values()), "missing JD:", missing)
    if missing:
        raise SystemExit("Missing exact JD snapshots. Only verified cases were imported.")


def read_rows(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]


def connect(path):
    db = sqlite3.connect(path)
    db.row_factory = sqlite3.Row
    db.execute("""CREATE TABLE IF NOT EXISTS decisions
                  (id TEXT PRIMARY KEY,label TEXT,reason TEXT,note TEXT,updated TEXT)""")
    return db


def save(db, ids, value):
    key, label = value["id"], value["label"]
    reason, note = value.get("reason", ""), value.get("note", "")
    if (key not in ids or label not in (*LABELS, "unsure", "") or reason not in REASONS
            or not isinstance(note, str) or len(note) > 2000):
        raise ValueError("Invalid decision")
    with db:
        if label:
            db.execute("INSERT OR REPLACE INTO decisions VALUES (?,?,?,?,?)",
                       (key, label, reason, note.strip(), datetime.now(timezone.utc).isoformat()))
        else:
            db.execute("DELETE FROM decisions WHERE id=?", (key,))


def export(rows, decisions, split):
    for row in rows:
        decision = decisions.get(row["id"])
        if row["split"] == split and decision and decision["label"] in LABELS:
            sample = {k: row[k] for k in ("id", "company", "title", "jd", "departments", "snapshot", "split")}
            yield {**sample, **decision, "rubric": row.get("rubric", "infra-v1")}


def review_server(home, port):
    path = home/"candidates.jsonl"
    lock = Lock()
    cached = None

    def refresh():
        # Publish the rows and their ID set together when sync replaces the file.
        nonlocal cached
        with lock:
            stamp = path.stat().st_mtime_ns
            if cached is None or stamp != cached[0]:
                rows = sorted(read_rows(path), key=lambda r: r["id"])
                cached = stamp, rows, {r["id"] for r in rows}
            return cached[1:]

    refresh()
    database = home/"labels.sqlite"
    with closing(connect(database)):
        pass

    class Handler(BaseHTTPRequestHandler):
        timeout = 15

        @property
        def host(self):
            return "127.0.0.1:" + str(self.server.server_port)

        def reply(self, body, mime="application/json", status=200):
            self.send_response(status)
            self.send_header("Content-Type", mime+"; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Frame-Options", "DENY")
            self.send_header("X-Content-Type-Options", "nosniff")
            self.end_headers()
            self.wfile.write(body.encode())

        def do_GET(self):
            if self.headers.get("Host") != self.host:
                return self.send_error(403)
            if self.path == "/":
                page = Path(__file__).with_name("review.html").read_text()
                if home.name.startswith("random-"):
                    page = page.replace("人工标注", "随机盲标 · " + home.name)
                if home.name == "calibration-v7":
                    page = page.replace("人工标注", "开发集复标 · V7")
                if home.name in {"calibration-v7", "random-v2"}:
                    page = re.sub(r'<a href="/(?:golden|dev)\.jsonl".*?</a>', '', page)
                return self.reply(page, "text/html")
            rows, _ = refresh()
            if self.path == "/status":
                state = home/"sync.json"
                meta = json.loads(state.read_text()) if state.exists() else {}
                return self.reply(json.dumps(dict(total=len(rows), updated=meta.get("updated"))))
            with closing(connect(database)) as db:
                labels = {r["id"]: dict(r) for r in db.execute("SELECT * FROM decisions")}
            if self.path == "/queue":
                blind = [{k: row[k] for k in ("id", "company", "title", "jd", "url")} for row in rows]
                return self.reply(json.dumps(dict(rows=blind, labels=labels), ensure_ascii=False))
            if self.path in ("/golden.jsonl", "/dev.jsonl"):
                if home.name in {"calibration-v7", "random-v2"}:
                    return self.send_error(404)
                split = "test" if self.path == "/golden.jsonl" else "dev"
                samples = list(export(rows, labels, split))
                if not samples:
                    return self.reply("这组还没有人工确认的样本。", "text/plain", 404)
                return self.reply("".join(json.dumps(s, ensure_ascii=False)+"\n" for s in samples),
                                  "application/x-ndjson")
            return self.send_error(404)

        def do_POST(self):
            if (self.path != "/label" or self.headers.get("Host") != self.host
                    or self.headers.get("Origin") != "http://"+self.host
                    or self.headers.get_content_type() != "application/json"):
                return self.send_error(403)
            try:
                size = int(self.headers.get("Content-Length", "0"))
                if not 0 < size <= 20000:
                    raise ValueError
                value = json.loads(self.rfile.read(size))
                _, ids = refresh()
                with closing(connect(database)) as db:
                    save(db, ids, value)
            except (ValueError, KeyError, TypeError):
                return self.send_error(400)
            return self.reply('{"ok":true}')

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)


def serve(home, port):
    with review_server(home, port) as server:
        print(f"http://127.0.0.1:{server.server_port}", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("command", choices=("prepare", "serve"))
    parser.add_argument("--feed", type=Path, default=OUTPUT)
    parser.add_argument("--port", type=int, default=8770)
    args = parser.parse_args()
    HOME.mkdir(parents=True, exist_ok=True, mode=0o700)
    if args.command == "prepare":
        prepare(args.feed, HOME/"candidates.jsonl")
    else:
        serve(HOME, args.port)
