# Benchmark Report — `BM-0363` (`blockworks-foundation/mango-v4`)

- **Repository:** [blockworks-foundation/mango-v4](https://github.com/blockworks-foundation/mango-v4)
- **Pinned Commit:** [`ee671d24bb4f`](https://github.com/blockworks-foundation/mango-v4/commit/ee671d24bb4f9386adc2d146f5180d4760838222)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W3`, `W3-D03-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:00:46Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 199 |
| **Symbols Indexed** | 872 |
| **Graph Edges** | 1,164 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,964 ms (4.96 s) |
| **Total Findings** | **32** |
| **Confirmed / Heuristic** | 24 / 8 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 29 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-SOLANA` | 30 |
| `SMG-ENG-INT` | 1 |
| `SMG-SOL-ARBITRARY-CPI` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/blockworks-foundation/mango-v4.git /tmp/repro-BM-0363
smg scan /tmp/repro-BM-0363 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
