# Benchmark Report — `BM-0340` (`OffchainLabs/nitro-contracts`)

- **Repository:** [OffchainLabs/nitro-contracts](https://github.com/OffchainLabs/nitro-contracts)
- **Pinned Commit:** [`b60e33f44b83`](https://github.com/OffchainLabs/nitro-contracts/commit/b60e33f44b839f3609da4004862970d12d914ffa)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W2`, `W2-D03-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:58:32Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 141 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 678 ms (0.68 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 5 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ACCESS` | 2 |
| `SMG-WEB3-UUPS-UNINIT` | 2 |
| `SMG-WEB3-ROUNDING` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/OffchainLabs/nitro-contracts.git /tmp/repro-BM-0340
smg scan /tmp/repro-BM-0340 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
