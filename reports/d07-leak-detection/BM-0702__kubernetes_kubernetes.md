# Benchmark Report — `BM-0702` (`kubernetes/kubernetes`)

- **Repository:** [kubernetes/kubernetes](https://github.com/kubernetes/kubernetes)
- **Pinned Commit:** [`6892fb29c376`](https://github.com/kubernetes/kubernetes/commit/6892fb29c376b8129f9ee6de0e3ca531cc0af443)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W1`, `D07-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:54:18Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 2,344 |
| **Symbols Indexed** | 14,719 |
| **Graph Edges** | 16,611 |
| **Entry Routes** | 29 |
| **Wall-Clock Duration** | 10,526 ms (10.53 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 5 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 3 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-TLS` | 2 |
| `SMG-ENG-DEADLOCK` | 2 |
| `SMG-CFG-DOCKER` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/kubernetes/kubernetes.git /tmp/repro-BM-0702
smg scan /tmp/repro-BM-0702 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
