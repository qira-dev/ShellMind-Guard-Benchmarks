# Benchmark Report — `BM-0362` (`Kamino-Finance/klend`)

- **Repository:** [Kamino-Finance/klend](https://github.com/Kamino-Finance/klend)
- **Pinned Commit:** [`c3258aaab68c`](https://github.com/Kamino-Finance/klend/commit/c3258aaab68c1820fb0e34cab33d0d5e09ebf118)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W3`, `W3-D03-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:00:39Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 107 |
| **Symbols Indexed** | 942 |
| **Graph Edges** | 883 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,769 ms (4.77 s) |
| **Total Findings** | **21** |
| **Confirmed / Heuristic** | 20 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 13 |
| `HIGH` | 8 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-SOLANA` | 15 |
| `SMG-SOL-ARBITRARY-CPI` | 4 |
| `SMG-SOL-INIT-IF-NEEDED` | 1 |
| `SMG-SOL-PDA-NONCANONICAL` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Kamino-Finance/klend.git /tmp/repro-BM-0362
smg scan /tmp/repro-BM-0362 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
