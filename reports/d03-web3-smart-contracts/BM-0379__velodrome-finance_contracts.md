# Benchmark Report — `BM-0379` (`velodrome-finance/contracts`)

- **Repository:** [velodrome-finance/contracts](https://github.com/velodrome-finance/contracts)
- **Pinned Commit:** [`b3065d8b6702`](https://github.com/velodrome-finance/contracts/commit/b3065d8b6702b14b094f9f6046b752cc9f78c43b)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W4`, `W4-D03-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:04:46Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 75 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 541 ms (0.54 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 9 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 9 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ACCESS` | 4 |
| `SMG-WEB3-ROUNDING` | 3 |
| `SMG-WEB3-REPLAY` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/velodrome-finance/contracts.git /tmp/repro-BM-0379
smg scan /tmp/repro-BM-0379 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
