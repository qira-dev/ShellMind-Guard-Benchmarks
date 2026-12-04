# Benchmark Report — `BM-0486` (`isc-projects/bind9`)

- **Repository:** [isc-projects/bind9](https://github.com/isc-projects/bind9)
- **Pinned Commit:** [`9e36aa929eb0`](https://github.com/isc-projects/bind9/commit/9e36aa929eb00b752def6f15257c7d17b0d5d29d)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:20:36Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 408 |
| **Symbols Indexed** | 4,319 |
| **Graph Edges** | 6,004 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,213 ms (5.21 s) |
| **Total Findings** | **46** |
| **Confirmed / Heuristic** | 0 / 46 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 45 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 45 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/isc-projects/bind9.git /tmp/repro-BM-0486
smg scan /tmp/repro-BM-0486 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
