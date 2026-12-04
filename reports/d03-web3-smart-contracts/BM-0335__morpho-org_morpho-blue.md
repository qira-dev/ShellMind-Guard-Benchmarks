# Benchmark Report — `BM-0335` (`morpho-org/morpho-blue`)

- **Repository:** [morpho-org/morpho-blue](https://github.com/morpho-org/morpho-blue)
- **Pinned Commit:** [`e9df9fba6288`](https://github.com/morpho-org/morpho-blue/commit/e9df9fba6288dec1323ad10d57e915f9089098ec)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W2`, `W2-D03-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:58:10Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 34 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 222 ms (0.22 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-REPLAY` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/morpho-org/morpho-blue.git /tmp/repro-BM-0335
smg scan /tmp/repro-BM-0335 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
