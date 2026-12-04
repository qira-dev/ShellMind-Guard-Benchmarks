# Benchmark Report — `BM-0406` (`1inch/limit-order-protocol`)

- **Repository:** [1inch/limit-order-protocol](https://github.com/1inch/limit-order-protocol)
- **Pinned Commit:** [`50bd13003156`](https://github.com/1inch/limit-order-protocol/commit/50bd1300315606a3d32e9021898374c9d0dc2335)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W5`, `W5-D03-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:07:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 54 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 296 ms (0.30 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 4 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ORACLE-STALE` | 3 |
| `SMG-WEB3-ACCESS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/1inch/limit-order-protocol.git /tmp/repro-BM-0406
smg scan /tmp/repro-BM-0406 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
