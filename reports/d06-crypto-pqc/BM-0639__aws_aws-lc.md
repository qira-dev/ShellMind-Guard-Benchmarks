# Benchmark Report — `BM-0639` (`aws/aws-lc`)

- **Repository:** [aws/aws-lc](https://github.com/aws/aws-lc)
- **Pinned Commit:** [`5f092fe7125a`](https://github.com/aws/aws-lc/commit/5f092fe7125a8ed86468ea3e2c4d36178bd03395)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W2`, `W2-D06-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:48:17Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 276 |
| **Symbols Indexed** | 2,725 |
| **Graph Edges** | 4,194 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,651 ms (3.65 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 0 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/aws/aws-lc.git /tmp/repro-BM-0639
smg scan /tmp/repro-BM-0639 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
