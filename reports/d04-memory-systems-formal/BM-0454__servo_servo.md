# Benchmark Report — `BM-0454` (`servo/servo`)

- **Repository:** [servo/servo](https://github.com/servo/servo)
- **Pinned Commit:** [`8a2a9a3fa4e3`](https://github.com/servo/servo/commit/8a2a9a3fa4e36f682822391bb13c4630bfc1b644)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W2`, `W2-D04-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:15:34Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 100 |
| **Symbols Indexed** | 1,724 |
| **Graph Edges** | 2,361 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,938 ms (3.94 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 0 / 9 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 9 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 9 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/servo/servo.git /tmp/repro-BM-0454
smg scan /tmp/repro-BM-0454 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
