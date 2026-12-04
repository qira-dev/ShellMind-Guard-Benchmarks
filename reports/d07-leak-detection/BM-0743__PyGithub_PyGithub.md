# Benchmark Report — `BM-0743` (`PyGithub/PyGithub`)

- **Repository:** [PyGithub/PyGithub](https://github.com/PyGithub/PyGithub)
- **Pinned Commit:** [`30aacf6c43b4`](https://github.com/PyGithub/PyGithub/commit/30aacf6c43b44513305d1d569493b926c8ab18f4)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W4`, `W4-D07-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:59:10Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 183 |
| **Symbols Indexed** | 3,402 |
| **Graph Edges** | 548 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,161 ms (3.16 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AI-PICKLE-RCE` | 1 |
| `SMG-PATH-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/PyGithub/PyGithub.git /tmp/repro-BM-0743
smg scan /tmp/repro-BM-0743 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
