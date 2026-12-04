# Benchmark Report — `BM-0468` (`simdjson/simdjson`)

- **Repository:** [simdjson/simdjson](https://github.com/simdjson/simdjson)
- **Pinned Commit:** [`63f98b70f856`](https://github.com/simdjson/simdjson/commit/63f98b70f8564afffd9b0d1e2c9124e294a4a312)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:17:58Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 286 |
| **Symbols Indexed** | 2,707 |
| **Graph Edges** | 7,671 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,611 ms (5.61 s) |
| **Total Findings** | **22** |
| **Confirmed / Heuristic** | 0 / 22 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 22 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 22 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/simdjson/simdjson.git /tmp/repro-BM-0468
smg scan /tmp/repro-BM-0468 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
