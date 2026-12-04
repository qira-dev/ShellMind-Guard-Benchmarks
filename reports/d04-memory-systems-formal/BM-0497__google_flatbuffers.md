# Benchmark Report — `BM-0497` (`google/flatbuffers`)

- **Repository:** [google/flatbuffers](https://github.com/google/flatbuffers)
- **Pinned Commit:** [`5eb190f00005`](https://github.com/google/flatbuffers/commit/5eb190f00005b8dd1aa4f7ab2db9f01a39e3c76d)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-21`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:22:21Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 208 |
| **Symbols Indexed** | 4,778 |
| **Graph Edges** | 17,388 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,639 ms (5.64 s) |
| **Total Findings** | **19** |
| **Confirmed / Heuristic** | 1 / 18 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 18 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 18 |
| `SMG-MOB-STORAGE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/google/flatbuffers.git /tmp/repro-BM-0497
smg scan /tmp/repro-BM-0497 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
