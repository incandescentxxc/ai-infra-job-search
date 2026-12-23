"""Transport only classification labels, explanations and usage between runners."""
import argparse
import json
import re

from daily import DAILY, jev, luna

FILE = DAILY / "labels.json"


def compact(model, item):
    if model == "jev":
        fit = item["answers"]["fit"]
        return {"answers": {"fit": {"choice": fit["choice"], "confidence": fit.get("confidence")}},
                "usage": {"input_tokens": item["usage"]["input_tokens"]}}
    return {"answer": {k: item["answer"][k] for k in ("choice", "reason", "verified")}}


def transfer(restore):
    labels = json.loads(FILE.read_text()) if FILE.exists() else {}
    for model, path in (("jev", jev.CACHE), ("luna", luna.OUTPUT)):
        path.mkdir(exist_ok=True, parents=True)
        entries = labels.setdefault(model, {})
        if restore:
            for key, value in entries.items():
                if not re.fullmatch("[0-9a-f]{64}", key):
                    raise ValueError("Invalid cache key")
                target = path / (key + ".json")
                if not target.exists():
                    target.write_text(json.dumps(compact(model, value)))
        else:
            for file in path.glob("*.json"):
                if re.fullmatch("[0-9a-f]{64}", file.stem):
                    entries[file.stem] = compact(model, json.loads(file.read_text()))
        print(model, len(entries))
    if not restore:
        FILE.write_text(json.dumps(labels, ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--restore", action="store_true")
    transfer(parser.parse_args().restore)
