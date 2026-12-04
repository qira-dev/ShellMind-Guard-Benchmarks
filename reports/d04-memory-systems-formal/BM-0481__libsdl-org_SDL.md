# Benchmark Report — `BM-0481` (`libsdl-org/SDL`)

- **Repository:** [libsdl-org/SDL](https://github.com/libsdl-org/SDL)
- **Pinned Commit:** [`6d9f2a2879bd`](https://github.com/libsdl-org/SDL/commit/6d9f2a2879bd904d8ee682aba446c7e04747b363)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:20:03Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 509 |
| **Symbols Indexed** | 3,717 |
| **Graph Edges** | 3,801 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 7,561 ms (7.56 s) |
| **Total Findings** | **13** |
| **Confirmed / Heuristic** | 4 / 9 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 9 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 9 |
| `SMG-ENG-INT` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/libsdl-org/SDL.git /tmp/repro-BM-0481
smg scan /tmp/repro-BM-0481 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
