# Benchmark Report — `BM-0330` (`lidofinance/core`)

- **Repository:** [lidofinance/core](https://github.com/lidofinance/core)
- **Pinned Commit:** [`2bd532298d85`](https://github.com/lidofinance/core/commit/2bd532298d85cdf520169fdc0c5fb0cc9baf03c3)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W2`, `W2-D03-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:57:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 340 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,803 ms (1.80 s) |
| **Total Findings** | **14** |
| **Confirmed / Heuristic** | 14 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 7 |
| `HIGH` | 7 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ACCESS` | 14 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/lidofinance/core.git /tmp/repro-BM-0330
smg scan /tmp/repro-BM-0330 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
