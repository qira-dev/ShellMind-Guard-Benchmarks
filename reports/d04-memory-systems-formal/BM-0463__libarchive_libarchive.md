# Benchmark Report — `BM-0463` (`libarchive/libarchive`)

- **Repository:** [libarchive/libarchive](https://github.com/libarchive/libarchive)
- **Pinned Commit:** [`d8f47bcb6737`](https://github.com/libarchive/libarchive/commit/d8f47bcb67378c00ec2000e5f2fd092dcd52351d)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:17:10Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 594 |
| **Symbols Indexed** | 3,173 |
| **Graph Edges** | 6,349 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 9,313 ms (9.31 s) |
| **Total Findings** | **131** |
| **Confirmed / Heuristic** | 39 / 92 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 37 |
| `HIGH` | 77 |
| `MEDIUM` | 17 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 85 |
| `SMG-ENG-INT` | 26 |
| `SMG-ENG-LEAK` | 19 |
| `SMG-CMDI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/libarchive/libarchive.git /tmp/repro-BM-0463
smg scan /tmp/repro-BM-0463 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
