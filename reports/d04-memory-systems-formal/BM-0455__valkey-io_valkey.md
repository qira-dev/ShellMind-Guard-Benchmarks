# Benchmark Report — `BM-0455` (`valkey-io/valkey`)

- **Repository:** [valkey-io/valkey](https://github.com/valkey-io/valkey)
- **Pinned Commit:** [`def339eb4ea1`](https://github.com/valkey-io/valkey/commit/def339eb4ea1c95560f9791575f862691d067735)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:15:57Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 789 |
| **Symbols Indexed** | 6,441 |
| **Graph Edges** | 20,261 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 10,823 ms (10.82 s) |
| **Total Findings** | **110** |
| **Confirmed / Heuristic** | 10 / 100 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 99 |
| `MEDIUM` | 5 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 94 |
| `SMG-ENG-LEAK` | 8 |
| `SMG-ENG-INT` | 3 |
| `SMG-PATH-001` | 3 |
| `SMG-CMDI-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/valkey-io/valkey.git /tmp/repro-BM-0455
smg scan /tmp/repro-BM-0455 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
