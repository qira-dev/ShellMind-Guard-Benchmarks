# Benchmark Report — `BM-0437` (`postgres/postgres`)

- **Repository:** [postgres/postgres](https://github.com/postgres/postgres)
- **Pinned Commit:** [`a775ff711a0c`](https://github.com/postgres/postgres/commit/a775ff711a0ce9efaa405f9a7d92c6f49d3413f8)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W2`, `W2-D04-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:11:52Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 156 |
| **Symbols Indexed** | 5,118 |
| **Graph Edges** | 6,598 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 7,830 ms (7.83 s) |
| **Total Findings** | **163** |
| **Confirmed / Heuristic** | 28 / 135 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 27 |
| `HIGH` | 133 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 158 |
| `SMG-ENG-LEAK` | 4 |
| `SMG-ENG-INT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/postgres/postgres.git /tmp/repro-BM-0437
smg scan /tmp/repro-BM-0437 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
