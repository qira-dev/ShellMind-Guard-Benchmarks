# Benchmark Report — `BM-0324` (`coral-xyz/anchor`)

- **Repository:** [coral-xyz/anchor](https://github.com/coral-xyz/anchor)
- **Pinned Commit:** [`67fdc270a3b2`](https://github.com/coral-xyz/anchor/commit/67fdc270a3b29b137885a6e078ce8f338217a195)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W1`, `D03-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:56:32Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,375 |
| **Symbols Indexed** | 4,112 |
| **Graph Edges** | 3,865 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 16,834 ms (16.83 s) |
| **Total Findings** | **339** |
| **Confirmed / Heuristic** | 334 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 217 |
| `HIGH` | 119 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-SOLANA` | 279 |
| `SMG-SOL-ARBITRARY-CPI` | 54 |
| `SMG-DEP-001` | 2 |
| `SMG-FE-ERR` | 2 |
| `SMG-SOL-INIT-IF-NEEDED` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/coral-xyz/anchor.git /tmp/repro-BM-0324
smg scan /tmp/repro-BM-0324 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
