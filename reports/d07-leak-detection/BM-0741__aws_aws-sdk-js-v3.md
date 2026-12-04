# Benchmark Report — `BM-0741` (`aws/aws-sdk-js-v3`)

- **Repository:** [aws/aws-sdk-js-v3](https://github.com/aws/aws-sdk-js-v3)
- **Pinned Commit:** [`555251942606`](https://github.com/aws/aws-sdk-js-v3/commit/5552519426067d5442ee21774cabb44679a9b947)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W4`, `W4-D07-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:59:00Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 20 |
| **Symbols Indexed** | 19 |
| **Graph Edges** | 4 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 120 ms (0.12 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/aws/aws-sdk-js-v3.git /tmp/repro-BM-0741
smg scan /tmp/repro-BM-0741 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
