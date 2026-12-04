# Benchmark Report — `BM-0358` (`beefyfinance/beefy-contracts`)

- **Repository:** [beefyfinance/beefy-contracts](https://github.com/beefyfinance/beefy-contracts)
- **Pinned Commit:** [`2efe6f1a5db0`](https://github.com/beefyfinance/beefy-contracts/commit/2efe6f1a5db07a0fd85fa6a132a1bd0ceaf60669)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W3`, `W3-D03-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:00:16Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 5 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 73 ms (0.07 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ERC4626-INFLATION` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/beefyfinance/beefy-contracts.git /tmp/repro-BM-0358
smg scan /tmp/repro-BM-0358 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
