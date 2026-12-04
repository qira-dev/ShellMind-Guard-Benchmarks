# Benchmark Report — `BM-0394` (`pontem-network/liquidswap`)

- **Repository:** [pontem-network/liquidswap](https://github.com/pontem-network/liquidswap)
- **Pinned Commit:** [`1c5afd0c103a`](https://github.com/pontem-network/liquidswap/commit/1c5afd0c103ad4e131c3d2c21c8bc23f7e4f8e35)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W4`, `W4-D03-26`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:06:00Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 18 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 70 ms (0.07 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-MOVE` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/pontem-network/liquidswap.git /tmp/repro-BM-0394
smg scan /tmp/repro-BM-0394 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
