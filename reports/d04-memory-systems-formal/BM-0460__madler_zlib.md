# Benchmark Report — `BM-0460` (`madler/zlib`)

- **Repository:** [madler/zlib](https://github.com/madler/zlib)
- **Pinned Commit:** [`a28e8d5acad5`](https://github.com/madler/zlib/commit/a28e8d5acad59823917e4e556a87584a803ac15e)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:16:56Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 89 |
| **Symbols Indexed** | 612 |
| **Graph Edges** | 779 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,166 ms (2.17 s) |
| **Total Findings** | **34** |
| **Confirmed / Heuristic** | 15 / 19 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 11 |
| `HIGH` | 15 |
| `MEDIUM` | 8 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-INT` | 9 |
| `SMG-MEM-BOUNDS` | 9 |
| `SMG-CICD-002` | 8 |
| `SMG-ENG-LEAK` | 4 |
| `SMG-PATH-001` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/madler/zlib.git /tmp/repro-BM-0460
smg scan /tmp/repro-BM-0460 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
