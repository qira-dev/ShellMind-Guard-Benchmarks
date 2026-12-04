# Benchmark Report — `BM-0041` (`go-chi/chi`)

- **Repository:** [go-chi/chi](https://github.com/go-chi/chi)
- **Pinned Commit:** [`c64ed7d6635f`](https://github.com/go-chi/chi/commit/c64ed7d6635f33a8b2feaff7dcfa55677023ac7d)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:04:36Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 64 |
| **Symbols Indexed** | 328 |
| **Graph Edges** | 547 |
| **Entry Routes** | 68 |
| **Wall-Clock Duration** | 345 ms (0.34 s) |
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
git clone --depth 1 https://github.com/go-chi/chi.git /tmp/repro-BM-0041
smg scan /tmp/repro-BM-0041 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
