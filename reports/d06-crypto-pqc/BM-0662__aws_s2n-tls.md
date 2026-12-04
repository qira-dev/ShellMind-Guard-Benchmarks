# Benchmark Report — `BM-0662` (`aws/s2n-tls`)

- **Repository:** [aws/s2n-tls](https://github.com/aws/s2n-tls)
- **Pinned Commit:** [`176512aefe18`](https://github.com/aws/s2n-tls/commit/176512aefe18bd171a10ead182bf73d8c2539889)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W4`, `W4-D06-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:51:14Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 274 |
| **Symbols Indexed** | 1,544 |
| **Graph Edges** | 1,832 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,821 ms (1.82 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 1 / 1 |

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
| `SMG-MEM-BOUNDS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/aws/s2n-tls.git /tmp/repro-BM-0662
smg scan /tmp/repro-BM-0662 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
