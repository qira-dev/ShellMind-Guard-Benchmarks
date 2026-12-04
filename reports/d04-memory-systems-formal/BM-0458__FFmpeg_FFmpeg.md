# Benchmark Report — `BM-0458` (`FFmpeg/FFmpeg`)

- **Repository:** [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg)
- **Pinned Commit:** [`c707d0ca3164`](https://github.com/FFmpeg/FFmpeg/commit/c707d0ca3164d6abd6dca3df97304d6feef0faf4)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:16:24Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,175 |
| **Symbols Indexed** | 7,549 |
| **Graph Edges** | 21,900 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 16,028 ms (16.03 s) |
| **Total Findings** | **134** |
| **Confirmed / Heuristic** | 13 / 121 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 13 |
| `HIGH` | 121 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 134 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/FFmpeg/FFmpeg.git /tmp/repro-BM-0458
smg scan /tmp/repro-BM-0458 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
