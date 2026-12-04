# Benchmark Report — `BM-0417` (`Ellipsis-Labs/phoenix-v1`)

- **Repository:** [Ellipsis-Labs/phoenix-v1](https://github.com/Ellipsis-Labs/phoenix-v1)
- **Pinned Commit:** [`6ae54af5f07f`](https://github.com/Ellipsis-Labs/phoenix-v1/commit/6ae54af5f07f4d0ae8430b08cbe81d10432cd34c)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W5`, `W5-D03-23`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:07:52Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 45 |
| **Symbols Indexed** | 325 |
| **Graph Edges** | 254 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,304 ms (1.30 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SOL-ARBITRARY-CPI` | 1 |
| `SMG-SOL-PDA-NONCANONICAL` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Ellipsis-Labs/phoenix-v1.git /tmp/repro-BM-0417
smg scan /tmp/repro-BM-0417 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
