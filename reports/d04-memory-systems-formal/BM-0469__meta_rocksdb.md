# Benchmark Report — `BM-0469` (`meta/rocksdb`)

- **Repository:** [meta/rocksdb](https://github.com/meta/rocksdb)
- **Pinned Commit:** [`557c5d28b30f`](https://github.com/meta/rocksdb/commit/557c5d28b30fe1ecf55a2c3aba3aac6bc2678f6b)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:18:07Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 355 |
| **Symbols Indexed** | 7,998 |
| **Graph Edges** | 28,455 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 12,683 ms (12.68 s) |
| **Total Findings** | **66** |
| **Confirmed / Heuristic** | 36 / 30 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 17 |
| `HIGH` | 49 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 38 |
| `SMG-ENG-DEADLOCK` | 20 |
| `SMG-ENG-INT` | 8 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/meta/rocksdb.git /tmp/repro-BM-0469
smg scan /tmp/repro-BM-0469 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
