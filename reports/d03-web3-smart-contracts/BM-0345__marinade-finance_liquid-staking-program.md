# Benchmark Report — `BM-0345` (`marinade-finance/liquid-staking-program`)

- **Repository:** [marinade-finance/liquid-staking-program](https://github.com/marinade-finance/liquid-staking-program)
- **Pinned Commit:** [`b6e463b2877b`](https://github.com/marinade-finance/liquid-staking-program/commit/b6e463b2877b945b727a67edc302700d6f0bffb8)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W2`, `W2-D03-19`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:59:22Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 53 |
| **Symbols Indexed** | 193 |
| **Graph Edges** | 109 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,004 ms (1.00 s) |
| **Total Findings** | **14** |
| **Confirmed / Heuristic** | 14 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 8 |
| `HIGH` | 6 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SOL-ARBITRARY-CPI` | 8 |
| `SMG-SOL-PDA-NONCANONICAL` | 5 |
| `SMG-WEB3-SOLANA` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/marinade-finance/liquid-staking-program.git /tmp/repro-BM-0345
smg scan /tmp/repro-BM-0345 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
