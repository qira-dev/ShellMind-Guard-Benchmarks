# Benchmark Report — `BM-0438` (`duckdb/duckdb`)

- **Repository:** [duckdb/duckdb](https://github.com/duckdb/duckdb)
- **Pinned Commit:** [`68f07121dea1`](https://github.com/duckdb/duckdb/commit/68f07121dea12e1fd5abb4ae9d8b7fda20dab91a)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W2`, `W2-D04-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:12:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 371 |
| **Symbols Indexed** | 7,516 |
| **Graph Edges** | 28,211 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 9,197 ms (9.20 s) |
| **Total Findings** | **53** |
| **Confirmed / Heuristic** | 12 / 41 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 49 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 41 |
| `SMG-ENG-DEADLOCK` | 12 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/duckdb/duckdb.git /tmp/repro-BM-0438
smg scan /tmp/repro-BM-0438 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
