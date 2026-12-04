# Benchmark Report — `BM-0360` (`raydium-io/raydium-amm`)

- **Repository:** [raydium-io/raydium-amm](https://github.com/raydium-io/raydium-amm)
- **Pinned Commit:** [`9c54069c6bd8`](https://github.com/raydium-io/raydium-amm/commit/9c54069c6bd86d52cd6622705b98c274ee33ba4a)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W3`, `W3-D03-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:00:28Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 9 |
| **Symbols Indexed** | 120 |
| **Graph Edges** | 145 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,345 ms (1.34 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 3 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SOL-ARBITRARY-CPI` | 2 |
| `SMG-SOL-PDA-NONCANONICAL` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/raydium-io/raydium-amm.git /tmp/repro-BM-0360
smg scan /tmp/repro-BM-0360 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
