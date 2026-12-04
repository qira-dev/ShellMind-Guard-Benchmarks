# Benchmark Report — `BM-0390` (`jup-ag/jupiter-cpi`)

- **Repository:** [jup-ag/jupiter-cpi](https://github.com/jup-ag/jupiter-cpi)
- **Pinned Commit:** [`12bc5f67b94a`](https://github.com/jup-ag/jupiter-cpi/commit/12bc5f67b94a2c3edc74d6e721a19442124a0bad)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W4`, `W4-D03-22`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:05:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1 |
| **Symbols Indexed** | 6 |
| **Graph Edges** | 1 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 107 ms (0.11 s) |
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
git clone --depth 1 https://github.com/jup-ag/jupiter-cpi.git /tmp/repro-BM-0390
smg scan /tmp/repro-BM-0390 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
