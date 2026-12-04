#!/usr/bin/env python3
"""Rebuild README.md, per-domain INDEX.md files, and data/summary.json from manifest + results.jsonl."""

import json
import os
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = ROOT / "manifest" / "master_manifest.json"
RESULTS_PATH = ROOT / "data" / "results.jsonl"
SUMMARY_PATH = ROOT / "data" / "summary.json"
README_PATH = ROOT / "README.md"

SMG_VERSION = "v3.0.9"
SMG_SHA256 = "d833e7dbbdc7d2ab1d41604c389288f2dbb9b6d95cc219f90393d6d10ed65ea8"


def load_results():
    latest = {}
    if RESULTS_PATH.exists():
        with RESULTS_PATH.open("r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                    latest[rec["id"]] = rec
                except json.JSONDecodeError:
                    continue
    return latest


def fmt_ms(ms):
    if ms is None:
        return "-"
    if ms < 1000:
        return f"{int(ms)} ms"
    return f"{ms / 1000:.2f} s"


def main():
    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    results = load_results()
    targets = manifest["targets"]
    batches = manifest["batches"]

    now_utc = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    by_batch = defaultdict(list)
    by_domain = defaultdict(list)
    for t in targets:
        by_batch[t["batch"]].append(t)
        by_domain[t["domain_code"]].append(t)

    total_targets = len(targets)
    done_ok = 0
    done_err = 0
    total_files = 0
    total_symbols = 0
    total_edges = 0
    total_duration_ms = 0
    total_findings = 0
    zero_finding_repos = 0
    sev_totals = Counter()
    rule_totals = Counter()

    for t in targets:
        r = results.get(t["id"])
        if not r:
            continue
        if r.get("status") == "ok":
            done_ok += 1
            total_files += r.get("files_scanned") or 0
            total_symbols += r.get("symbols") or 0
            total_edges += r.get("edges") or 0
            total_duration_ms += r.get("duration_ms") or 0
            fc = r.get("findings_total") or 0
            total_findings += fc
            if fc == 0:
                zero_finding_repos += 1
            for sev, cnt in (r.get("by_severity") or {}).items():
                sev_totals[sev] += cnt
            for rule, cnt in (r.get("by_rule") or {}).items():
                rule_totals[rule] += cnt
        else:
            done_err += 1

    done_all = done_ok + done_err
    pct = (done_all / total_targets * 100.0) if total_targets else 0.0

    # Write per-domain INDEX.md files
    domain_meta = {}
    for b in batches:
        domain_meta[b["domain_code"]] = (b["domain_name"], b["domain_slug"])

    for dcode, dtargets in sorted(by_domain.items()):
        dname, dslug = domain_meta[dcode]
        idx_path = ROOT / "reports" / dslug / "INDEX.md"
        idx_path.parent.mkdir(parents=True, exist_ok=True)
        d_ok = sum(1 for t in dtargets if results.get(t["id"], {}).get("status") == "ok")
        d_err = sum(1 for t in dtargets if results.get(t["id"]) and results[t["id"]].get("status") != "ok")
        d_files = sum((results.get(t["id"], {}).get("files_scanned") or 0) for t in dtargets if results.get(t["id"], {}).get("status") == "ok")
        d_find = sum((results.get(t["id"], {}).get("findings_total") or 0) for t in dtargets if results.get(t["id"], {}).get("status") == "ok")
        d_zero = sum(1 for t in dtargets if results.get(t["id"], {}).get("status") == "ok" and (results[t["id"]].get("findings_total") or 0) == 0)

        lines = [
            f"# {dcode} — {dname}",
            "",
            f"- **Engine:** ShellMind Guard `{SMG_VERSION}`",
            f"- **Progress:** {d_ok + d_err} / {len(dtargets)} (`{d_ok}` ok, `{d_err}` failed/timeout)",
            f"- **Files Scanned:** {d_files:,} | **Total Findings:** {d_find:,} | **Zero-Finding Targets:** {d_zero}",
            f"- **Updated:** {now_utc}",
            "",
            "| ID | Batch | Target | Commit | Files | Time | Findings | Report |",
            "| :--- | :---: | :--- | :---: | :---: | :---: | :---: | :---: |",
        ]
        for t in dtargets:
            r = results.get(t["id"])
            rep_name = Path(t["report_path"]).name
            if r and r.get("status") == "ok":
                sha = (r.get("commit_sha") or "-")[:8]
                files_s = f"{r.get('files_scanned', 0):,}"
                dur_s = fmt_ms(r.get("duration_ms"))
                fc_s = str(r.get("findings_total", 0))
                rep_link = f"[Report](./{rep_name})"
            elif r:
                sha = "-"
                files_s = "-"
                dur_s = fmt_ms(r.get("duration_ms"))
                fc_s = f"`{r.get('status')}`"
                rep_link = f"[Report](./{rep_name})"
            else:
                sha = "-"
                files_s = "-"
                dur_s = "-"
                fc_s = "pending"
                rep_link = "-"
            lines.append(
                f"| `{t['id']}` | `{t['batch']}` | `{t['repo']}` | `{sha}` | {files_s} | {dur_s} | {fc_s} | {rep_link} |"
            )
        lines.append("")
        idx_path.write_text("\n".join(lines), encoding="utf-8")

    # Build Master README.md
    md = [
        f"# ShellMind Guard `{SMG_VERSION}` — 1,015-Target Real-World Security Benchmark",
        "",
        f"Reproducible, zero-shortcut benchmark corpus evaluating **[ShellMind Guard `{SMG_VERSION}`](https://github.com/qira-dev/ShellMind-Guard/releases/tag/{SMG_VERSION})** across **1,015 real-world targets** (`957` unique public GitHub repositories + `58` live DAST/TLS targets) spanning **11 security domains** and **17 execution batches (`B01`–`B17`)**.",
        "",
        "## Live Benchmark Scorecard",
        "",
        "| Metric | Value |",
        "| :--- | :--- |",
        f"| **Engine Version** | `ShellMind Guard {SMG_VERSION}` (`177` rules) |",
        f"| **Binary SHA256** | `{SMG_SHA256}` |",
        f"| **Progress** | **{done_all:,} / {total_targets:,} ({pct:.1f}%)** — `{done_ok}` completed, `{done_err}` errors/timeouts, `{total_targets - done_all}` pending |",
        f"| **Total Source Files Scanned** | **{total_files:,}** (`{total_symbols:,}` symbols, `{total_edges:,}` graph edges) |",
        f"| **Cumulative Scan Time** | **{fmt_ms(total_duration_ms)}** |",
        f"| **Total Findings (All Severities)** | **{total_findings:,}** (`CRITICAL`: {sev_totals.get('CRITICAL', 0):,}, `HIGH`: {sev_totals.get('HIGH', 0):,}, `MEDIUM`: {sev_totals.get('MEDIUM', 0):,}, `LOW`: {sev_totals.get('LOW', 0):,}, `INFO`: {sev_totals.get('INFO', 0):,}) |",
        f"| **Zero-Finding Targets** | **{zero_finding_repos:,}** / `{done_ok}` completed |",
        f"| **Last Updated** | `{now_utc}` |",
        "",
        "## Domain Overview (`D01`–`D11`)",
        "",
        "| Domain | Name | Targets | Done | Files | Findings | Zero-Finding | Index |",
        "| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]

    for dcode in sorted(by_domain.keys()):
        dtargets = by_domain[dcode]
        dname, dslug = domain_meta[dcode]
        d_done = sum(1 for t in dtargets if t["id"] in results)
        d_files = sum((results[t["id"]].get("files_scanned") or 0) for t in dtargets if t["id"] in results and results[t["id"]].get("status") == "ok")
        d_find = sum((results[t["id"]].get("findings_total") or 0) for t in dtargets if t["id"] in results and results[t["id"]].get("status") == "ok")
        d_zero = sum(1 for t in dtargets if t["id"] in results and results[t["id"]].get("status") == "ok" and (results[t["id"]].get("findings_total") or 0) == 0)
        md.append(
            f"| `{dcode}` | {dname} | {len(dtargets)} | {d_done}/{len(dtargets)} | {d_files:,} | {d_find:,} | {d_zero} | [INDEX](./reports/{dslug}/INDEX.md) |"
        )

    md.extend([
        "",
        "## Execution Batch Plan (`B01`–`B17`)",
        "",
        "| Batch | Domain | Part | Mode | Targets | Completed | Status |",
        "| :---: | :--- | :---: | :---: | :---: | :---: | :---: |",
    ])
    for b in batches:
        bt = by_batch[b["batch"]]
        b_ok = sum(1 for t in bt if results.get(t["id"], {}).get("status") == "ok")
        b_done = sum(1 for t in bt if t["id"] in results)
        if b_done == 0:
            st = "Pending"
        elif b_done < len(bt):
            st = f"In Progress ({b_done}/{len(bt)})"
        else:
            st = f"Done ({b_ok}/{len(bt)} ok)"
        md.append(
            f"| `{b['batch']}` | `{b['domain_code']}` — {b['domain_name']} | {b['part']} | `{b['mode']}` | {b['count']} | {b_done}/{len(bt)} | {st} |"
        )

    if rule_totals:
        md.extend([
            "",
            "## Top Triggered Rules Across Completed Targets",
            "",
            "| Rule ID | Total Count |",
            "| :--- | :---: |",
        ])
        for rule_id, cnt in rule_totals.most_common(20):
            md.append(f"| `{rule_id}` | {cnt:,} |")

    md.extend([
        "",
        "## Methodology & Responsible Disclosure",
        "",
        "- See [`METHODOLOGY.md`](./METHODOLOGY.md) for full hardware specs, binary verification, cloning/timeout policy, and reproducibility commands.",
        "- **Responsible Disclosure:** Individual reports publish aggregate, reproducible telemetry only (pinned commit SHA, file/symbol counts, scan time, severity & Rule-ID counts) — never raw third-party code snippets or sensitive token values.",
        "",
    ])
    README_PATH.write_text("\n".join(md), encoding="utf-8")

    summary = {
        "engine_version": SMG_VERSION,
        "binary_sha256": SMG_SHA256,
        "updated_utc": now_utc,
        "total_targets": total_targets,
        "completed_ok": done_ok,
        "completed_err": done_err,
        "pending": total_targets - done_all,
        "total_files_scanned": total_files,
        "total_symbols": total_symbols,
        "total_edges": total_edges,
        "total_duration_ms": total_duration_ms,
        "total_findings": total_findings,
        "zero_finding_targets": zero_finding_repos,
        "by_severity": dict(sev_totals),
        "top_rules": dict(rule_totals.most_common(30)),
    }
    SUMMARY_PATH.parent.mkdir(parents=True, exist_ok=True)
    SUMMARY_PATH.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(f"DASHBOARD REBUILT: {done_all}/{total_targets} ({pct:.1f}%) | files={total_files:,} | findings={total_findings:,}")


if __name__ == "__main__":
    main()
