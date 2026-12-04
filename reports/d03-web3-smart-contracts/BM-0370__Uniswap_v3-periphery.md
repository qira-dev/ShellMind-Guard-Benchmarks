# Benchmark Report — `BM-0370` (`Uniswap/v3-periphery`)

- **Repository:** [Uniswap/v3-periphery](https://github.com/Uniswap/v3-periphery)
- **Pinned Commit:** [`24ccf014fe7f`](https://github.com/Uniswap/v3-periphery/commit/24ccf014fe7f81d74a14c1689d6fdf123f280e45)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W4`, `W4-D03-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:04:15Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 77 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 239 ms (0.24 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 7 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-SPOT-ORACLE` | 4 |
| `SMG-WEB3-ACCESS` | 1 |
| `SMG-WEB3-FLASHLOAN-AUTH` | 1 |
| `SMG-WEB3-REPLAY` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Uniswap/v3-periphery.git /tmp/repro-BM-0370
smg scan /tmp/repro-BM-0370 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
