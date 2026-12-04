# Benchmark Report — `BM-0494` (`nanomq/nanomq`)

- **Repository:** [nanomq/nanomq](https://github.com/nanomq/nanomq)
- **Pinned Commit:** [`4fc0dcfb7999`](https://github.com/nanomq/nanomq/commit/4fc0dcfb7999f75d9883d4a338506fda189e0500)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:21:57Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 55 |
| **Symbols Indexed** | 382 |
| **Graph Edges** | 471 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 909 ms (0.91 s) |
| **Total Findings** | **44** |
| **Confirmed / Heuristic** | 33 / 11 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 32 |
| `HIGH` | 9 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 36 |
| `SMG-ENG-INT` | 4 |
| `SMG-ENG-LEAK` | 3 |
| `SMG-CMDI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/nanomq/nanomq.git /tmp/repro-BM-0494
smg scan /tmp/repro-BM-0494 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
