# Benchmark Report — `BM-0392` (`pyth-network/pyth-crosschain`)

- **Repository:** [pyth-network/pyth-crosschain](https://github.com/pyth-network/pyth-crosschain)
- **Pinned Commit:** [`511def93bb69`](https://github.com/pyth-network/pyth-crosschain/commit/511def93bb69c1c0835660effb3676c90233e1ab)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W4`, `W4-D03-24`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:05:49Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 130 |
| **Symbols Indexed** | 234 |
| **Graph Edges** | 80 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,223 ms (1.22 s) |
| **Total Findings** | **17** |
| **Confirmed / Heuristic** | 16 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 10 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ACCESS` | 6 |
| `SMG-WEB3-UUPS-UNINIT` | 4 |
| `SMG-WEB3-SOLANA` | 3 |
| `SMG-DEP-001` | 1 |
| `SMG-SOL-INIT-IF-NEEDED` | 1 |
| `SMG-SOL-PDA-NONCANONICAL` | 1 |
| `SMG-WEB3-REPLAY` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/pyth-network/pyth-crosschain.git /tmp/repro-BM-0392
smg scan /tmp/repro-BM-0392 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
