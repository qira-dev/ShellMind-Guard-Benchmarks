# Benchmark Report — `BM-0354` (`fraxfinance/frax-solidity`)

- **Repository:** [fraxfinance/frax-solidity](https://github.com/fraxfinance/frax-solidity)
- **Pinned Commit:** [`2702e7e14721`](https://github.com/fraxfinance/frax-solidity/commit/2702e7e147212b85a28e198a7eba1c3bab9119db)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W3`, `W3-D03-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:59:59Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 15 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 221 ms (0.22 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 6 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-REENTRANCY` | 2 |
| `SMG-WEB3-ROUNDING` | 2 |
| `SMG-WEB3-ACCESS` | 1 |
| `SMG-WEB3-ORACLE-STALE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/fraxfinance/frax-solidity.git /tmp/repro-BM-0354
smg scan /tmp/repro-BM-0354 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
