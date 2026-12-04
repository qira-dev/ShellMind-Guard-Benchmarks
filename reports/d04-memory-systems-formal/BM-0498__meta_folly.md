# Benchmark Report — `BM-0498` (`meta/folly`)

- **Repository:** [meta/folly](https://github.com/meta/folly)
- **Pinned Commit:** [`edf4ac3b82c7`](https://github.com/meta/folly/commit/edf4ac3b82c73dcffa4129b11475a78ab95448b1)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-22`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:22:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 385 |
| **Symbols Indexed** | 5,394 |
| **Graph Edges** | 12,420 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 6,492 ms (6.49 s) |
| **Total Findings** | **10** |
| **Confirmed / Heuristic** | 4 / 6 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 6 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 7 |
| `SMG-ENG-DEADLOCK` | 2 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/meta/folly.git /tmp/repro-BM-0498
smg scan /tmp/repro-BM-0498 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
