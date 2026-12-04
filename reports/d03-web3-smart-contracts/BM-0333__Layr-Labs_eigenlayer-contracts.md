# Benchmark Report — `BM-0333` (`Layr-Labs/eigenlayer-contracts`)

- **Repository:** [Layr-Labs/eigenlayer-contracts](https://github.com/Layr-Labs/eigenlayer-contracts)
- **Pinned Commit:** [`29b57bf10103`](https://github.com/Layr-Labs/eigenlayer-contracts/commit/29b57bf1010366d840b55213634efe72f66b6358)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W2`, `W2-D03-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:58:01Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 94 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 687 ms (0.69 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ACCESS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Layr-Labs/eigenlayer-contracts.git /tmp/repro-BM-0333
smg scan /tmp/repro-BM-0333 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
