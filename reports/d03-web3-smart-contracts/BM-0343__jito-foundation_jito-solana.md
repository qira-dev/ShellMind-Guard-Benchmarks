# Benchmark Report — `BM-0343` (`jito-foundation/jito-solana`)

- **Repository:** [jito-foundation/jito-solana](https://github.com/jito-foundation/jito-solana)
- **Pinned Commit:** [`3e664340d9ab`](https://github.com/jito-foundation/jito-solana/commit/3e664340d9ab217bf3eb3875e60801ce0ba0a07f)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W2`, `W2-D03-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:58:43Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 241 |
| **Symbols Indexed** | 442 |
| **Graph Edges** | 299 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,017 ms (5.02 s) |
| **Total Findings** | **136** |
| **Confirmed / Heuristic** | 109 / 27 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 104 |
| `HIGH` | 31 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SOL-ARBITRARY-CPI` | 104 |
| `SMG-MEM-BOUNDS` | 27 |
| `SMG-ENG-INT` | 2 |
| `SMG-SOL-PDA-NONCANONICAL` | 2 |
| `SMG-DEP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/jito-foundation/jito-solana.git /tmp/repro-BM-0343
smg scan /tmp/repro-BM-0343 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
