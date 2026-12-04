# Benchmark Report — `BM-0487` (`NLnetLabs/unbound`)

- **Repository:** [NLnetLabs/unbound](https://github.com/NLnetLabs/unbound)
- **Pinned Commit:** [`fb0e07fa9a40`](https://github.com/NLnetLabs/unbound/commit/fb0e07fa9a401e33fdc732eebebe229f9ea8f2d6)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:20:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 35 |
| **Symbols Indexed** | 843 |
| **Graph Edges** | 1,436 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,437 ms (1.44 s) |
| **Total Findings** | **16** |
| **Confirmed / Heuristic** | 2 / 14 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 9 |
| `MEDIUM` | 6 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 8 |
| `SMG-ENG-LEAK` | 7 |
| `SMG-ENG-INT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/NLnetLabs/unbound.git /tmp/repro-BM-0487
smg scan /tmp/repro-BM-0487 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
