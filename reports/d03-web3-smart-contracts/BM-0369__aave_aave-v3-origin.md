# Benchmark Report — `BM-0369` (`aave/aave-v3-origin`)

- **Repository:** [aave/aave-v3-origin](https://github.com/aave/aave-v3-origin)
- **Pinned Commit:** [`5c2eb37f3995`](https://github.com/aave/aave-v3-origin/commit/5c2eb37f39959dd491ba97fdc2af94bb4ee88f41)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W4`, `W4-D03-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:04:07Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 195 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 595 ms (0.59 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 6 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-FLASHLOAN-AUTH` | 3 |
| `SMG-WEB3-ORACLE` | 2 |
| `SMG-WEB3-ACCESS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/aave/aave-v3-origin.git /tmp/repro-BM-0369
smg scan /tmp/repro-BM-0369 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
