"""Encrypted, append-only delivery of JD snapshots to the local review queue."""
from argparse import ArgumentParser
from datetime import datetime, timezone
import fcntl
import gzip
from hashlib import sha256
import io
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory

from review import HOME, OUTPUT, prepare, read_rows, split_for

ROOT = "https://raw.githubusercontent.com/incandescentxxc/ai-infra-job-search/dashboard-data/review/"
CERT = Path(__file__).with_name("review-recipient.pem")
OPENSSL = shutil.which("openssl") or "/opt/homebrew/bin/openssl"
HEX = re.compile("[0-9a-f]{64}")


def atomic(path, data):
    tmp = path.with_suffix(".tmp")
    tmp.write_bytes(data)
    tmp.replace(path)


def cms(payload, key, encrypt):
    options = (["-encrypt", "-aes-256-gcm", "-outform", "DER", str(key)] if encrypt else
               ["-decrypt", "-inform", "DER", "-inkey", str(key)])
    return subprocess.run([OPENSSL, "cms", "-binary", *options], input=payload,
                          stdout=subprocess.PIPE, check=True, timeout=60).stdout


def pack(rows, folder, cert=CERT):
    folder.mkdir(parents=True, exist_ok=True)
    path = folder/"index.json"
    batches = json.loads(path.read_text()) if path.exists() else {}
    seen = {key for ids in batches.values() for key in ids}
    new = {row["id"]: row for row in rows if row["id"] not in seen}
    if new:
        plain = json.dumps(list(new.values()), ensure_ascii=False).encode()
        data = cms(gzip.compress(plain), cert, True)
        batch = sha256(data).hexdigest()
        atomic(folder/(batch+".cms"), data)
        batches[batch] = list(new)
    atomic(path, json.dumps(batches, separators=(",", ":")).encode())
    print("Archived new review snapshots:",len(new))
    return batches


def publish():
    # Start from an empty temporary candidate file, never an annotated developer directory.
    with TemporaryDirectory() as temp:
        target = Path(temp)/"batch.jsonl"
        try:
            prepare(OUTPUT, target)
        except SystemExit:
            if not target.exists():
                raise
            print("::warning::Missing exact JD snapshots, retry on next refresh")
        pack(read_rows(target), Path("published/review"))


def download(name):
    return subprocess.check_output(["curl", "-fsS", "--max-time", "60", "--retry", "2", ROOT+name])


def sync(home=HOME, fetch=download):
    with (home/"sync.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        target = home/"candidates.jsonl"
        rows = {r["id"]: r for r in read_rows(target)} if target.exists() else {}
        before = len(rows)
        index = json.loads(fetch("index.json"))
        for batch, ids in index.items():
            if not HEX.fullmatch(batch) or not all(HEX.fullmatch(k) for k in ids):
                raise ValueError("Invalid review manifest")
            if all(k in rows for k in ids):
                continue
            payload = fetch(batch+".cms")
            if sha256(payload).hexdigest() != batch:
                raise ValueError("Review batch checksum mismatch")
            plain = cms(payload, home/"recipient.key", False)
            with gzip.GzipFile(fileobj=io.BytesIO(plain)) as archive:
                samples = json.loads(archive.read(64*1024*1024))
            if [r["id"] for r in samples] != ids:
                raise ValueError("Review manifest mismatch")
            for row in samples:
                if not row["jd"] or row["split"] != split_for(row["jd"]):
                    raise ValueError("Invalid sample")
                rows.setdefault(row["id"], row)
        if len(rows) != before or not target.exists():
            atomic(target, "".join(json.dumps(r, ensure_ascii=False)+"\n" for r in rows.values()).encode())
        state = dict(updated=datetime.now(timezone.utc).isoformat(), added=len(rows)-before, total=len(rows))
        atomic(home/"sync.json",json.dumps(state).encode())
        print(state)
        return state


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("command", choices=["publish", "sync"])
    args = parser.parse_args()
    if args.command == "publish":
        publish()
    else:
        os.umask(0o077)
        HOME.mkdir(parents=True,exist_ok=True)
        sync()
