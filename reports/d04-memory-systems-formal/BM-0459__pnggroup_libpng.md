# Benchmark Report — `BM-0459` (`pnggroup/libpng`)

- **Repository:** [pnggroup/libpng](https://github.com/pnggroup/libpng)
- **Pinned Commit:** [`0fdef309cc33`](https://github.com/pnggroup/libpng/commit/0fdef309cc33a24081943c2ae4096950426e0216)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:16:51Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 172 |
| **Symbols Indexed** | 1,630 |
| **Graph Edges** | 2,236 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,548 ms (2.55 s) |
| **Total Findings** | **123** |
| **Confirmed / Heuristic** | 73 / 50 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 47 |
| `HIGH` | 66 |
| `MEDIUM` | 10 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 84 |
| `SMG-ENG-LEAK` | 19 |
| `SMG-ENG-INT` | 12 |
| `SMG-PATH-001` | 7 |
| `SMG-CICD-002` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/pnggroup/libpng.git /tmp/repro-BM-0459
smg scan /tmp/repro-BM-0459 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
