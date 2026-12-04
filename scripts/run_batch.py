#!/usr/bin/env python3
"""Resumable, sequential, zero-shortcut benchmark runner for ShellMind Guard v3.0.9."""

import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "manifest" / "master_manifest.json"
RESULTS_PATH = ROOT / "data" / "results.jsonl"
TMP_BASE = Path.home() / ".cache" / "smg_bench_tmp"
SMG_BIN = Path("/home/km-abdullah/ShellMind-Guard/target/release/smg")


def binary_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_completed_ok() -> set:
    done = set()
    if RESULTS_PATH.exists():
        with RESULTS_PATH.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                    if rec.get("status") == "ok":
                        done.add(rec["id"])
                except json.JSONDecodeError:
                    continue
    return done


def append_result(rec: dict):
    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with RESULTS_PATH.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec) + "\n")
        f.flush()
        os.fsync(f.fileno())


def clone_repo(repo: str, sparse_paths: list, dest: Path, clone_timeout: int = 300) -> tuple[bool, str, str]:
    url = f"https://github.com/{repo}.git"
    env = os.environ.copy()
    env["GIT_TERMINAL_PROMPT"] = "0"
    if sparse_paths:
        cmd = ["git", "clone", "--depth", "1", "--filter=blob:none", "--sparse", url, str(dest)]
    else:
        cmd = ["git", "clone", "--depth", "1", url, str(dest)]
    try:
        res = subprocess.run(cmd, capture_output=True, text=True, timeout=clone_timeout, env=env)
        if res.returncode != 0:
            # Retry plain shallow clone without filter if sparse failed
            if dest.exists():
                shutil.rmtree(dest, ignore_errors=True)
            res = subprocess.run(
                ["git", "clone", "--depth", "1", url, str(dest)],
                capture_output=True,
                text=True,
                timeout=clone_timeout,
                env=env,
            )
            if res.returncode != 0:
                return False, "", (res.stderr or res.stdout).strip()[:300]
        elif sparse_paths:
            subprocess.run(
                ["git", "-C", str(dest), "sparse-checkout", "set", "--no-cone", *sparse_paths],
                capture_output=True,
                text=True,
                timeout=120,
                env=env,
            )
        sha_res = subprocess.run(
            ["git", "-C", str(dest), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            timeout=15,
        )
        sha = sha_res.stdout.strip() if sha_res.returncode == 0 else "unknown"
        return True, sha, ""
    except subprocess.TimeoutExpired:
        return False, "", f"git clone timed out after {clone_timeout}s"


def extract_json_payload(stdout: str):
    stdout = stdout.strip()
    if not stdout:
        return None
    try:
        return json.loads(stdout)
    except json.JSONDecodeError:
        # Handle any leading diagnostic text before '{'
        idx = stdout.find("{")
        if idx != -1:
            try:
                return json.loads(stdout[idx:])
            except json.JSONDecodeError:
                return None
    return None


def write_repo_report(target: dict, rec: dict):
    rep_path = ROOT / target["report_path"]
    rep_path.parent.mkdir(parents=True, exist_ok=True)
    repo = target["repo"]
    sha = rec.get("commit_sha") or "unknown"
    repo_url = f"https://github.com/{repo}"
    commit_link = f"[`{sha[:12]}`]({repo_url}/commit/{sha})" if sha not in ("", "unknown", "-") else "`unknown`"

    lines = [
        f"# Benchmark Report — `{target['id']}` (`{repo}`)",
        "",
        f"- **Repository:** [{repo}]({repo_url})",
        f"- **Pinned Commit:** {commit_link}",
        f"- **Domain:** `{target['domain_code']}` — {target['domain_name']}",
        f"- **Batch / Wave Origin:** `{target['batch']}` (Wave `{target['wave']}`, `{target['orig_id']}`)",
        f"- **Target Category:** `{target['type']}`",
        f"- **Engine:** `ShellMind Guard {rec['engine_version']}` (SHA256: `{rec['binary_sha256'][:16]}...`)",
        f"- **Scanned At (UTC):** `{rec['scanned_utc']}`",
        f"- **Status:** `{rec['status']}`",
        "",
    ]

    if rec["status"] == "ok":
        by_sev = rec.get("by_severity") or {}
        by_conf = rec.get("by_confidence") or {}
        by_rule = rec.get("by_rule") or {}
        lines.extend([
            "## Scan Telemetry",
            "",
            "| Metric | Value |",
            "| :--- | :---: |",
            f"| **Files Scanned** | {rec.get('files_scanned', 0):,} |",
            f"| **Symbols Indexed** | {rec.get('symbols', 0):,} |",
            f"| **Graph Edges** | {rec.get('edges', 0):,} |",
            f"| **Entry Routes** | {rec.get('routes', 0):,} |",
            f"| **Wall-Clock Duration** | {rec.get('duration_ms', 0):,} ms ({rec.get('duration_ms', 0) / 1000:.2f} s) |",
            f"| **Total Findings** | **{rec.get('findings_total', 0):,}** |",
            f"| **Confirmed / Heuristic** | {by_conf.get('CONFIRMED', by_conf.get('Confirmed', 0)):,} / {by_conf.get('HEURISTIC', by_conf.get('Heuristic', 0)):,} |",
            "",
            "## Severity Breakdown",
            "",
            "| Severity | Count |",
            "| :--- | :---: |",
            f"| `CRITICAL` | {by_sev.get('CRITICAL', 0):,} |",
            f"| `HIGH` | {by_sev.get('HIGH', 0):,} |",
            f"| `MEDIUM` | {by_sev.get('MEDIUM', 0):,} |",
            f"| `LOW` | {by_sev.get('LOW', 0):,} |",
            f"| `INFO` | {by_sev.get('INFO', 0):,} |",
            "",
        ])
        if by_rule:
            lines.extend([
                "## Rule-ID Breakdown (Aggregate Counts Only)",
                "",
                "| Rule ID | Count |",
                "| :--- | :---: |",
            ])
            for rid, cnt in sorted(by_rule.items(), key=lambda kv: (-kv[1], kv[0])):
                lines.append(f"| `{rid}` | {cnt:,} |")
            lines.append("")
        else:
            lines.extend([
                "## Rule-ID Breakdown",
                "",
                "Zero findings reported on this snapshot.",
                "",
            ])
    else:
        lines.extend([
            "## Execution Note",
            "",
            f"- **Error:** `{rec.get('error', 'unknown error')}`",
            "",
        ])

    lines.extend([
        "## Reproduce Locally",
        "",
        "```bash",
        f"git clone --depth 1 https://github.com/{repo}.git /tmp/repro-{target['id']}",
        f"smg scan /tmp/repro-{target['id']} --json",
        "```",
        "",
        "> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.",
        "",
    ])
    rep_path.write_text("\n".join(lines), encoding="utf-8")


def run_static_target(target: dict, smg_ver: str, smg_hash: str, scan_timeout: int) -> dict:
    TMP_BASE.mkdir(parents=True, exist_ok=True)
    clone_dir = TMP_BASE / target["id"]
    if clone_dir.exists():
        shutil.rmtree(clone_dir, ignore_errors=True)

    scanned_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    rec = {
        "id": target["id"],
        "batch": target["batch"],
        "domain_code": target["domain_code"],
        "repo": target["repo"],
        "mode": "static",
        "engine_version": smg_ver,
        "binary_sha256": smg_hash,
        "scanned_utc": scanned_utc,
        "status": "error",
    }

    try:
        ok, sha, err = clone_repo(target["repo"], target.get("sparse_paths") or [], clone_dir)
        if not ok:
            rec["status"] = "clone_error"
            rec["error"] = err
            return rec
        rec["commit_sha"] = sha

        t0 = time.monotonic()
        try:
            proc = subprocess.run(
                [str(SMG_BIN), "scan", str(clone_dir), "--json"],
                capture_output=True,
                text=True,
                timeout=scan_timeout,
            )
            dur_ms = int((time.monotonic() - t0) * 1000)
        except subprocess.TimeoutExpired:
            rec["status"] = "scan_timeout"
            rec["duration_ms"] = int((time.monotonic() - t0) * 1000)
            rec["error"] = f"smg scan timed out after {scan_timeout}s"
            return rec

        payload = extract_json_payload(proc.stdout)
        if payload is None:
            rec["status"] = "parse_error"
            rec["duration_ms"] = dur_ms
            rec["exit_code"] = proc.returncode
            rec["error"] = (proc.stderr or proc.stdout).strip()[:300]
            return rec

        findings = payload.get("findings") or []
        by_sev = Counter()
        by_conf = Counter()
        by_rule = Counter()
        for f in findings:
            by_sev[str(f.get("severity") or "UNKNOWN").upper()] += 1
            by_conf[str(f.get("confidence") or "Unknown")] += 1
            by_rule[str(f.get("rule_id") or "UNKNOWN")] += 1

        stats = payload.get("stats") or payload.get("summary") or {}
        graph = payload.get("graph") or {}
        delta = payload.get("delta") or {}
        rec.update({
            "status": "ok",
            "exit_code": proc.returncode,
            "duration_ms": dur_ms,
            "files_scanned": graph.get("parsed_files", delta.get("total_files", payload.get("files_scanned", stats.get("files_scanned", 0)))),
            "symbols": graph.get("symbol_count", payload.get("symbols", stats.get("symbols", 0))),
            "edges": graph.get("edge_count", payload.get("edges", stats.get("edges", 0))),
            "routes": graph.get("route_entries", payload.get("routes", stats.get("routes", 0))),
            "findings_total": len(findings),
            "by_severity": dict(by_sev),
            "by_confidence": dict(by_conf),
            "by_rule": dict(by_rule),
        })
        return rec
    finally:
        if clone_dir.exists():
            shutil.rmtree(clone_dir, ignore_errors=True)


def main():
    ap = argparse.ArgumentParser(description="ShellMind Guard v3.0.9 Batch Benchmark Runner")
    ap.add_argument("--batch", nargs="+", help="Batch code(s), e.g. B01 B02")
    ap.add_argument("--id", nargs="+", help="Specific target ID(s), e.g. BM-0001")
    ap.add_argument("--timeout", type=int, default=600, help="Per-repo smg scan timeout in seconds")
    ap.add_argument("--force", action="store_true", help="Re-run even if already completed ok")
    ap.add_argument("--dry-run", action="store_true", help="List selected targets without scanning")
    args = ap.parse_args()

    if not SMG_BIN.exists():
        print(f"ERROR: SMG binary not found at {SMG_BIN}", file=sys.stderr)
        sys.exit(1)

    ver_out = subprocess.check_output([str(SMG_BIN), "--version"], text=True).strip()
    smg_ver = "v" + ver_out.split()[-1] if not ver_out.split()[-1].startswith("v") else ver_out.split()[-1]
    smg_hash = binary_sha256(SMG_BIN)

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    targets = manifest["targets"]

    selected = []
    for t in targets:
        if args.batch and t["batch"] not in args.batch:
            continue
        if args.id and t["id"] not in args.id:
            continue
        if t["mode"] != "static":
            continue
        selected.append(t)

    if not selected:
        print("No static targets matched the given filter.")
        return

    completed = set() if args.force else load_completed_ok()
    pending = [t for t in selected if t["id"] not in completed]

    print(f"[SMG-BENCH] Engine={smg_ver} ({smg_hash[:12]}) | Selected={len(selected)} | AlreadyOK={len(selected)-len(pending)} | Pending={len(pending)}")
    if args.dry_run:
        for t in pending[:15]:
            print(f"  DRY-RUN {t['id']} [{t['batch']}] {t['repo']} -> {t['report_path']}")
        if len(pending) > 15:
            print(f"  ... (+{len(pending) - 15} more)")
        return

    for idx, t in enumerate(pending, 1):
        print(f"[{idx}/{len(pending)}] {t['id']} ({t['batch']}) {t['repo']} ...", flush=True)
        rec = run_static_target(t, smg_ver, smg_hash, args.timeout)
        write_repo_report(t, rec)
        append_result(rec)
        if rec["status"] == "ok":
            print(
                f"  -> OK | sha={rec.get('commit_sha','')[:8]} | files={rec.get('files_scanned',0):,} | "
                f"{rec.get('duration_ms',0)}ms | findings={rec.get('findings_total',0)}",
                flush=True,
            )
        else:
            print(f"  -> {rec['status']} | {rec.get('error','')[:120]}", flush=True)

    # Rebuild master README + domain INDEX + summary.json
    subprocess.run([sys.executable, str(ROOT / "scripts" / "rebuild_dashboard.py")], check=True)


if __name__ == "__main__":
    main()
