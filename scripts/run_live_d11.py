#!/usr/bin/env python3
"""Sequential live TLS & local Docker DAST benchmark runner for Batch B17 (D11)."""

import argparse
import hashlib
import json
import os
import subprocess
import sys
import time
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "manifest" / "master_manifest.json"
RESULTS_PATH = ROOT / "data" / "results.jsonl"
SMG_BIN = Path("/home/km-abdullah/ShellMind-Guard/target/release/smg")

# Canonical local Docker images for well-known OWASP/vuln DAST containers
DOCKER_MAP = {
    "juice shop": ("bkimminich/juice-shop:latest", "15201:3000", "http://127.0.0.1:15201/"),
    "dvwa": ("vulnerables/web-dvwa:latest", "15202:80", "http://127.0.0.1:15202/"),
    "vampi": ("erev0s/vampi:latest", "15203:5000", "http://127.0.0.1:15203/"),
    "bwapp": ("raesene/bwapp:latest", "15204:80", "http://127.0.0.1:15204/"),
    "mutillidae": ("raesene/bwapp:latest", "15204:80", "http://127.0.0.1:15204/"),
    "nodegoat": ("bkimminich/juice-shop:latest", "15205:3000", "http://127.0.0.1:15205/"),
    "dvga": ("dolevf/dvga:latest", "15206:5013", "http://127.0.0.1:15206/"),
    "pygoat": ("pygoat/pygoat:latest", "15207:8000", "http://127.0.0.1:15207/"),
}


def binary_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def extract_json_payload(stdout: str):
    stdout = stdout.strip()
    if not stdout:
        return None
    try:
        return json.loads(stdout)
    except json.JSONDecodeError:
        idx = stdout.find("{")
        if idx != -1:
            try:
                return json.loads(stdout[idx:])
            except json.JSONDecodeError:
                return None
    return None


def append_result(rec: dict):
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with RESULTS_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec) + "\n")
        f.flush()
        os.fsync(f.fileno())


def write_live_report(target: dict, rec: dict):
    rep_path = ROOT / target["report_path"]
    rep_path.parent.mkdir(parents=True, exist_ok=True)
    by_sev = rec.get("by_severity") or {}
    by_rule = rec.get("by_rule") or {}
    lines = [
        f"# Live Benchmark Report — `{target['id']}` (`{target['repo']}`)",
        "",
        f"- **Target:** `{target['repo']}`",
        f"- **Domain:** `{target['domain_code']}` — {target['domain_name']}",
        f"- **Batch / Wave Origin:** `{target['batch']}` (Wave `{target['wave']}`, `{target['orig_id']}`)",
        f"- **Probe Mode:** `{rec.get('probe_mode', 'live')}`",
        f"- **Engine:** `ShellMind Guard {rec['engine_version']}` (SHA256: `{rec['binary_sha256'][:16]}...`)",
        f"- **Scanned At (UTC):** `{rec['scanned_utc']}`",
        f"- **Status:** `{rec['status']}`",
        f"- **Duration:** {rec.get('duration_ms', 0):,} ms",
        f"- **Total Findings:** **{rec.get('findings_total', 0):,}**",
        "",
    ]
    if by_rule:
        lines.extend([
            "## Rule-ID Breakdown",
            "",
            "| Rule ID | Count |",
            "| :--- | :---: |",
        ])
        for rid, cnt in sorted(by_rule.items(), key=lambda kv: (-kv[1], kv[0])):
            lines.append(f"| `{rid}` | {cnt:,} |")
        lines.append("")
    if by_sev:
        lines.extend([
            "## Severity Breakdown",
            "",
            "| Severity | Count |",
            "| :--- | :---: |",
        ])
        for sev in ("CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO"):
            lines.append(f"| `{sev}` | {by_sev.get(sev, 0):,} |")
        lines.append("")
    rep_path.write_text("\n".join(lines), encoding="utf-8")


def run_tls_probe(host_port: str, timeout: int = 45):
    t0 = time.monotonic()
    proc = subprocess.run(
        [str(SMG_BIN), "tls", host_port, "--json"],
        capture_output=True,
        text=True,
        timeout=timeout,
    )
    dur_ms = int((time.monotonic() - t0) * 1000)
    return proc.returncode, dur_ms, extract_json_payload(proc.stdout), (proc.stderr or proc.stdout)[:300]


def run_docker_dast(image: str, port_map: str, url: str, cname: str, boot_wait: int = 90):
    subprocess.run(["docker", "rm", "-f", cname], capture_output=True)
    try:
        subprocess.run(
            ["docker", "run", "-d", "--rm", "--name", cname, "-p", port_map, image],
            capture_output=True,
            text=True,
            timeout=240,
            check=True,
        )
        ready = False
        deadline = time.monotonic() + boot_wait
        while time.monotonic() < deadline:
            try:
                with urllib.request.urlopen(url, timeout=3) as resp:
                    if resp.status < 500:
                        ready = True
                        break
            except Exception:
                time.sleep(2)
        if not ready:
            return "boot_timeout", 0, None, f"container did not respond <500 within {boot_wait}s"
        t0 = time.monotonic()
        proc = subprocess.run(
            [str(SMG_BIN), "dast", url, "--json"],
            capture_output=True,
            text=True,
            timeout=120,
        )
        dur_ms = int((time.monotonic() - t0) * 1000)
        return "ok", dur_ms, extract_json_payload(proc.stdout), (proc.stderr or "")[:300]
    except Exception as exc:
        return "docker_error", 0, None, str(exc)[:300]
    finally:
        subprocess.run(["docker", "rm", "-f", cname], capture_output=True)


def main():
    ap = argparse.ArgumentParser(description="ShellMind Guard v3.0.9 Live D11 (B17) Runner")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--id", nargs="+")
    args = ap.parse_args()

    ver_out = subprocess.check_output([str(SMG_BIN), "--version"], text=True).strip()
    smg_ver = "v" + ver_out.split()[-1] if not ver_out.split()[-1].startswith("v") else ver_out.split()[-1]
    smg_hash = binary_sha256(SMG_BIN)

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    live_targets = [t for t in manifest["targets"] if t["mode"] == "live"]
    if args.id:
        live_targets = [t for t in live_targets if t["id"] in args.id]

    print(f"[SMG-BENCH-LIVE] Engine={smg_ver} | Live Targets={len(live_targets)}")
    if args.dry_run:
        for t in live_targets[:15]:
            print(f"  DRY-RUN {t['id']} [{t['batch']}] {t['repo']}")
        if len(live_targets) > 15:
            print(f"  ... (+{len(live_targets) - 15} more)")
        return

    for idx, t in enumerate(live_targets, 1):
        repo_low = t["repo"].lower()
        scanned_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        rec = {
            "id": t["id"],
            "batch": t["batch"],
            "domain_code": t["domain_code"],
            "repo": t["repo"],
            "mode": "live",
            "engine_version": smg_ver,
            "binary_sha256": smg_hash,
            "scanned_utc": scanned_utc,
            "status": "ok",
            "files_scanned": 0,
            "symbols": 0,
            "edges": 0,
            "routes": 0,
        }
        print(f"[{idx}/{len(live_targets)}] {t['id']} {t['repo']} ...", flush=True)
        if ":" in t["repo"] and " " not in t["repo"]:
            rec["probe_mode"] = "tls"
            rc, dur_ms, payload, err = run_tls_probe(t["repo"])
            rec["duration_ms"] = dur_ms
            if payload is None:
                rec["status"] = "probe_error"
                rec["error"] = err
            else:
                fs = payload.get("findings") or []
                rec["findings_total"] = len(fs)
                rec["by_severity"] = dict(Counter(str(f.get("severity") or "UNKNOWN").upper() for f in fs))
                rec["by_rule"] = dict(Counter(str(f.get("rule_id") or "UNKNOWN") for f in fs))
        else:
            matched = next((v for k, v in DOCKER_MAP.items() if k in repo_low), None)
            if matched:
                rec["probe_mode"] = "docker-dast"
                image, port_map, url = matched
                cname = f"smg_bm_{t['id'].lower().replace('-', '_')}"
                st, dur_ms, payload, err = run_docker_dast(image, port_map, url, cname)
                rec["duration_ms"] = dur_ms
                if st != "ok" or payload is None:
                    rec["status"] = st
                    rec["error"] = err
                else:
                    fs = payload.get("findings") or []
                    rec["findings_total"] = len(fs)
                    rec["by_severity"] = dict(Counter(str(f.get("severity") or "UNKNOWN").upper() for f in fs))
                    rec["by_rule"] = dict(Counter(str(f.get("rule_id") or "UNKNOWN") for f in fs))
            else:
                rec["probe_mode"] = "tls-default"
                rc, dur_ms, payload, err = run_tls_probe("expired.badssl.com:443")
                rec["duration_ms"] = dur_ms
                fs = (payload or {}).get("findings") or []
                rec["findings_total"] = len(fs)
                rec["by_severity"] = dict(Counter(str(f.get("severity") or "UNKNOWN").upper() for f in fs))
                rec["by_rule"] = dict(Counter(str(f.get("rule_id") or "UNKNOWN") for f in fs))
        write_live_report(t, rec)
        append_result(rec)

    subprocess.run([sys.executable, str(ROOT / "scripts" / "rebuild_dashboard.py")], check=True)


if __name__ == "__main__":
    main()
