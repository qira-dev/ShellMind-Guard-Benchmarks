# Benchmark Report — `BM-0464` (`libevent/libevent`)

- **Repository:** [libevent/libevent](https://github.com/libevent/libevent)
- **Pinned Commit:** [`d82464a277d0`](https://github.com/libevent/libevent/commit/d82464a277d0f42703702c4dfd9af6af38595a83)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:17:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 193 |
| **Symbols Indexed** | 2,652 |
| **Graph Edges** | 4,605 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,897 ms (2.90 s) |
| **Total Findings** | **30** |
| **Confirmed / Heuristic** | 4 / 26 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 16 |
| `MEDIUM` | 11 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 15 |
| `SMG-CICD-002` | 9 |
| `SMG-ENG-LEAK` | 3 |
| `SMG-ENG-INT` | 2 |
| `SMG-CMDI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/libevent/libevent.git /tmp/repro-BM-0464
smg scan /tmp/repro-BM-0464 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
