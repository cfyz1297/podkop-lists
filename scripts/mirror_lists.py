"""Guarded mirrors: preserve the last accepted bytes and stage changes for review."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import ipaddress
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import urllib.request
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
MIRRORS = ROOT / "mirrors"
MANIFEST = MIRRORS / "sources.json"
MAX_BYTES = 32 * 1024 * 1024

def assess(old, new):
    return {"added": sorted(new - old), "removed": sorted(old - new)}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def domain(value):
    value = value.lower().rstrip(".")
    # Podkop supports a domain suffix with a leading dot/+. and wildcard.
    value = value.removeprefix("+.").removeprefix("*.").removeprefix(".")
    ascii_name = value.encode("idna").decode("ascii")
    labels = ascii_name.split(".")
    if len(ascii_name) > 253 or not all(re.fullmatch(r"[a-z0-9_](?:[a-z0-9_-]{0,61}[a-z0-9_])?", label) for label in labels):
        raise ValueError(f"invalid domain: {value[:100]}")
    if not value:
        raise ValueError("empty domain")
    return ascii_name

def entries(data, kind, sing_box):
    if not data or len(data) > MAX_BYTES:
        raise ValueError("empty or oversized response")
    if kind == "srs":
        if data[:3] != b"SRS":
            raise ValueError("invalid SRS signature")
        with tempfile.TemporaryDirectory() as tmp:
            src, dst = Path(tmp)/"source.srs", Path(tmp)/"decoded.json"
            src.write_bytes(data)
            subprocess.run([sing_box, "rule-set", "decompile", "-o", str(dst), str(src)], check=True, capture_output=True, timeout=60)
            obj = json.loads(dst.read_text(encoding="utf-8"))
        rules = obj.get("rules")
        if not isinstance(rules, list) or not rules:
            raise ValueError("empty SRS rules")
        # Preserve condition type and rule structure; no flattening into suffixes.
        result = set()
        def visit(rule):
            for key, values in rule.items():
                if key == "rules":
                    for child in values:
                        visit(child)
                elif isinstance(values, list):
                    for value in values:
                        result.add(key + ":" + json.dumps(value, ensure_ascii=False, sort_keys=True))
                else:
                    result.add(key + ":" + json.dumps(values, ensure_ascii=False, sort_keys=True))
        for rule in rules:
            visit(rule)
        # Exact decoded structure is also recorded, so changes in grouping/inversion are reviewable.
        structure = sha(json.dumps(rules, ensure_ascii=False, sort_keys=True, separators=(",",":")).encode())
        return result, structure
    text = data.decode("utf-8-sig")
    result = set()
    for line in text.splitlines():
        value = line.split("#",1)[0].strip()
        if not value:
            continue
        if kind == "ip":
            result.add("ip:" + str(ipaddress.ip_network(value, strict=True)))
        else:
            domain(value)
            # Retain exact matching markers rather than treating them as equivalent.
            result.add("domain:" + value.lower())
    if not result:
        raise ValueError("empty list")
    return result, sha(json.dumps(sorted(result)).encode())

def fetch(url):
    if urlparse(url).scheme != "https":
        raise ValueError("HTTPS required")
    req = urllib.request.Request(url, headers={"User-Agent":"podkop-lists-guarded-mirror/1"})
    with urllib.request.urlopen(req, timeout=45) as response:
        if urlparse(response.geturl()).scheme != "https":
            raise ValueError("insecure redirect")
        data = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("oversized response")
    return data

def write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)

def run(sing_box):
    sources = json.loads(MANIFEST.read_text(encoding="utf-8"))
    report = {}
    failed = False
    with ThreadPoolExecutor(max_workers=8) as pool:
        downloads = {source["path"]: pool.submit(fetch, source["url"]) for source in sources}
    for source in sources:
        name, kind = source["path"], source["kind"]
        accepted, pending = MIRRORS/"accepted"/name, MIRRORS/"pending"/name
        try:
            old = accepted.read_bytes()
            new = downloads[name].result()
            old_entries, old_structure = entries(old, kind, sing_box)
            new_entries, new_structure = entries(new, kind, sing_box)
            delta = assess(old_entries, new_entries)
            if old == new:
                pending.unlink(missing_ok=True)
                continue
            if old_structure == new_structure and not any(delta.values()):
                write(accepted, new)
                pending.unlink(missing_ok=True)
                print("Equivalent update:", name)
            else:
                write(pending, new)
                report[name] = dict(delta, old_sha256=sha(old), candidate_sha256=sha(new),
                                    structure_changed=old_structure != new_structure, status="review")
                print(f"Review: {name} +{len(delta['added'])} -{len(delta['removed'])}")
        except Exception as exc:
            failed = True
            report[name] = {"status":"error", "error":str(exc)[:500]}
            print(f"Source error: {name}: {str(exc)[:200]}")
    write(MIRRORS/"review.json", (json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True)+"\n").encode())
    return failed

def approve(name, expected_hash, sing_box):
    sources = {item["path"]: item for item in json.loads(MANIFEST.read_text(encoding="utf-8"))}
    if name not in sources:
        raise ValueError("unknown source")
    pending = MIRRORS/"pending"/name
    data = pending.read_bytes()
    if sha(data) != expected_hash:
        raise ValueError("candidate SHA-256 mismatch")
    entries(data, sources[name]["kind"], sing_box)
    write(MIRRORS/"accepted"/name, data)
    pending.unlink()
    report_path = MIRRORS/"review.json"
    report = json.loads(report_path.read_text(encoding="utf-8"))
    report.pop(name, None)
    write(report_path, (json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True)+"\n").encode())

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--sing-box", default=os.environ.get("SING_BOX", "sing-box"))
    parser.add_argument("--approve", nargs=2, metavar=("PATH","SHA256"))
    args = parser.parse_args()
    if args.approve:
        approve(*args.approve, args.sing_box)
    else:
        raise SystemExit(1 if run(args.sing_box) else 0)
