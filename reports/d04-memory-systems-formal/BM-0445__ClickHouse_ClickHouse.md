# Benchmark Report — `BM-0445` (`ClickHouse/ClickHouse`)

- **Repository:** [ClickHouse/ClickHouse](https://github.com/ClickHouse/ClickHouse)
- **Pinned Commit:** [`1245abda26d6`](https://github.com/ClickHouse/ClickHouse/commit/1245abda26d6aa474706f9b10f7757fc32924dc6)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W2`, `W2-D04-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:13:51Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 389 |
| **Symbols Indexed** | 3,638 |
| **Graph Edges** | 8,936 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,612 ms (4.61 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 1 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-CORS` | 1 |
| `SMG-MEM-BOUNDS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ClickHouse/ClickHouse.git /tmp/repro-BM-0445
smg scan /tmp/repro-BM-0445 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
