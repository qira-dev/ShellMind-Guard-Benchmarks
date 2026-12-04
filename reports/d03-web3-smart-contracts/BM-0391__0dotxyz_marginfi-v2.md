# Benchmark Report — `BM-0391` (`0dotxyz/marginfi-v2`)

- **Repository:** [0dotxyz/marginfi-v2](https://github.com/0dotxyz/marginfi-v2)
- **Pinned Commit:** [`eaec844cebf0`](https://github.com/0dotxyz/marginfi-v2/commit/eaec844cebf0d926429032f2d5005fe37b7b9aaa)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W4`, `W4-D03-23`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:05:40Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 139 |
| **Symbols Indexed** | 722 |
| **Graph Edges** | 492 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,220 ms (5.22 s) |
| **Total Findings** | **29** |
| **Confirmed / Heuristic** | 28 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 5 |
| `HIGH` | 24 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-SOLANA` | 28 |
| `SMG-SOL-ARBITRARY-CPI` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/0dotxyz/marginfi-v2.git /tmp/repro-BM-0391
smg scan /tmp/repro-BM-0391 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
