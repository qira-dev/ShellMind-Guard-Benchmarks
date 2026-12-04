# Benchmark Report — `BM-0368` (`aave/aave-v3-periphery`)

- **Repository:** [aave/aave-v3-periphery](https://github.com/aave/aave-v3-periphery)
- **Pinned Commit:** [`8bb2493678bb`](https://github.com/aave/aave-v3-periphery/commit/8bb2493678bbb31532249f1e488fffe5f53a2d1a)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W3`, `W3-D03-22`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:04:02Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 57 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,784 ms (1.78 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 3 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-FLASHLOAN-AUTH` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/aave/aave-v3-periphery.git /tmp/repro-BM-0368
smg scan /tmp/repro-BM-0368 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
