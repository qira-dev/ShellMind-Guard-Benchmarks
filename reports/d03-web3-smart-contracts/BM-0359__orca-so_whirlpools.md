# Benchmark Report — `BM-0359` (`orca-so/whirlpools`)

- **Repository:** [orca-so/whirlpools](https://github.com/orca-so/whirlpools)
- **Pinned Commit:** [`cc683ec92acb`](https://github.com/orca-so/whirlpools/commit/cc683ec92acb5e7606caa3d8e514d9383e9c7c11)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W3`, `W3-D03-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:00:19Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 175 |
| **Symbols Indexed** | 694 |
| **Graph Edges** | 561 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,599 ms (5.60 s) |
| **Total Findings** | **15** |
| **Confirmed / Heuristic** | 15 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 13 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-SOLANA` | 10 |
| `SMG-SOL-ARBITRARY-CPI` | 5 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/orca-so/whirlpools.git /tmp/repro-BM-0359
smg scan /tmp/repro-BM-0359 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
