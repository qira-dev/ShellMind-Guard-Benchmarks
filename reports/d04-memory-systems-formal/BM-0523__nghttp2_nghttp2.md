# Benchmark Report — `BM-0523` (`nghttp2/nghttp2`)

- **Repository:** [nghttp2/nghttp2](https://github.com/nghttp2/nghttp2)
- **Pinned Commit:** [`1c993b06ab4c`](https://github.com/nghttp2/nghttp2/commit/1c993b06ab4cb0fd75583b42802a6637df605fc2)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-19`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:25:00Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 54 |
| **Symbols Indexed** | 662 |
| **Graph Edges** | 1,140 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,074 ms (1.07 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 0 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 5 |
| `SMG-ENG-LEAK` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/nghttp2/nghttp2.git /tmp/repro-BM-0523
smg scan /tmp/repro-BM-0523 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
