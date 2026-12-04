# Benchmark Report — `BM-0381` (`across-protocol/contracts`)

- **Repository:** [across-protocol/contracts](https://github.com/across-protocol/contracts)
- **Pinned Commit:** [`8133bbfdb467`](https://github.com/across-protocol/contracts/commit/8133bbfdb467bcace0fa1b5710a36b51c64ecbd2)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W4`, `W4-D03-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:04:54Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 197 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 621 ms (0.62 s) |
| **Total Findings** | **13** |
| **Confirmed / Heuristic** | 13 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 12 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ACCESS` | 8 |
| `SMG-WEB3-STORAGE` | 5 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/across-protocol/contracts.git /tmp/repro-BM-0381
smg scan /tmp/repro-BM-0381 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
