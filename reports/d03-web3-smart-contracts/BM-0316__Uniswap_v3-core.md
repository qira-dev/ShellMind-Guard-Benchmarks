# Benchmark Report — `BM-0316` (`Uniswap/v3-core`)

- **Repository:** [Uniswap/v3-core](https://github.com/Uniswap/v3-core)
- **Pinned Commit:** [`5ea68a77cb54`](https://github.com/Uniswap/v3-core/commit/5ea68a77cb541c6b3812df783be71ba8c081e25f)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W1`, `D03-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:55:52Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 90 |
| **Symbols Indexed** | 28 |
| **Graph Edges** | 14 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 462 ms (0.46 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 3 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 3 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DEP-001` | 4 |
| `SMG-WEB3-SPOT-ORACLE` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Uniswap/v3-core.git /tmp/repro-BM-0316
smg scan /tmp/repro-BM-0316 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
