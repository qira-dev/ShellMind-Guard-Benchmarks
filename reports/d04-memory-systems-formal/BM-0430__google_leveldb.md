# Benchmark Report — `BM-0430` (`google/leveldb`)

- **Repository:** [google/leveldb](https://github.com/google/leveldb)
- **Pinned Commit:** [`29465588d3df`](https://github.com/google/leveldb/commit/29465588d3dfdc80fba5e198037582b8fdb5dd60)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W1`, `D04-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:10:22Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 104 |
| **Symbols Indexed** | 1,102 |
| **Graph Edges** | 2,199 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 919 ms (0.92 s) |
| **Total Findings** | **18** |
| **Confirmed / Heuristic** | 10 / 8 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 10 |
| `HIGH` | 8 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 12 |
| `SMG-ENG-INT` | 6 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/google/leveldb.git /tmp/repro-BM-0430
smg scan /tmp/repro-BM-0430 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
