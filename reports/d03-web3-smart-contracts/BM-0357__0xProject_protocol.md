# Benchmark Report — `BM-0357` (`0xProject/protocol`)

- **Repository:** [0xProject/protocol](https://github.com/0xProject/protocol)
- **Pinned Commit:** [`2c8e51e36ccb`](https://github.com/0xProject/protocol/commit/2c8e51e36ccbafa39f7c9003f4087710665acb02)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W3`, `W3-D03-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:00:11Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 165 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 545 ms (0.55 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 9 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 7 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ACCESS` | 9 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/0xProject/protocol.git /tmp/repro-BM-0357
smg scan /tmp/repro-BM-0357 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
