# Benchmark Report — `BM-0664` (`h2o/picotls`)

- **Repository:** [h2o/picotls](https://github.com/h2o/picotls)
- **Pinned Commit:** [`e999a3d99808`](https://github.com/h2o/picotls/commit/e999a3d9980843905b6c3b0f519c8a59fa45efdb)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W4`, `W4-D06-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:51:27Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 24 |
| **Symbols Indexed** | 576 |
| **Graph Edges** | 617 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,953 ms (1.95 s) |
| **Total Findings** | **36** |
| **Confirmed / Heuristic** | 7 / 29 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 23 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 22 |
| `SMG-ENG-LEAK` | 7 |
| `SMG-ENG-INT` | 6 |
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/h2o/picotls.git /tmp/repro-BM-0664
smg scan /tmp/repro-BM-0664 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
