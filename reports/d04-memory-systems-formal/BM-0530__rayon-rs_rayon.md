# Benchmark Report — `BM-0530` (`rayon-rs/rayon`)

- **Repository:** [rayon-rs/rayon](https://github.com/rayon-rs/rayon)
- **Pinned Commit:** [`599425d4a4c6`](https://github.com/rayon-rs/rayon/commit/599425d4a4c64714632817f48496dbc53f656a90)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-26`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:25:38Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 25 |
| **Symbols Indexed** | 277 |
| **Graph Edges** | 324 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 499 ms (0.50 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/rayon-rs/rayon.git /tmp/repro-BM-0530
smg scan /tmp/repro-BM-0530 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
