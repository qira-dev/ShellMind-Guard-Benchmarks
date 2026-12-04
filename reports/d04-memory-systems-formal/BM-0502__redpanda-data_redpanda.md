# Benchmark Report — `BM-0502` (`redpanda-data/redpanda`)

- **Repository:** [redpanda-data/redpanda](https://github.com/redpanda-data/redpanda)
- **Pinned Commit:** [`d99448713fc7`](https://github.com/redpanda-data/redpanda/commit/d99448713fc75ac2d5f25021287cc00ffd8e5851)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-26`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:22:59Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 476 |
| **Symbols Indexed** | 3,102 |
| **Graph Edges** | 11,377 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,932 ms (3.93 s) |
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
git clone --depth 1 https://github.com/redpanda-data/redpanda.git /tmp/repro-BM-0502
smg scan /tmp/repro-BM-0502 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
