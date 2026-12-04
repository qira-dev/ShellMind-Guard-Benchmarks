# Benchmark Report — `BM-0531` (`apache/arrow-rs`)

- **Repository:** [apache/arrow-rs](https://github.com/apache/arrow-rs)
- **Pinned Commit:** [`e4920d88ae76`](https://github.com/apache/arrow-rs/commit/e4920d88ae760ee68eeb2604eb82e7f09536cd20)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-27`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:25:42Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 207 |
| **Symbols Indexed** | 3,986 |
| **Graph Edges** | 5,501 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 6,086 ms (6.09 s) |
| **Total Findings** | **48** |
| **Confirmed / Heuristic** | 5 / 43 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 48 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 47 |
| `SMG-ENG-INT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/apache/arrow-rs.git /tmp/repro-BM-0531
smg scan /tmp/repro-BM-0531 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
