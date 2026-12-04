# Benchmark Report — `BM-0374` (`sky-ecosystem/dss-allocator`)

- **Repository:** [sky-ecosystem/dss-allocator](https://github.com/sky-ecosystem/dss-allocator)
- **Pinned Commit:** [`6e99d87374cf`](https://github.com/sky-ecosystem/dss-allocator/commit/6e99d87374cff66e93fe44c55d4ed240dac1c3dc)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W4`, `W4-D03-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:04:27Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 17 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 119 ms (0.12 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-SPOT-ORACLE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/sky-ecosystem/dss-allocator.git /tmp/repro-BM-0374
smg scan /tmp/repro-BM-0374 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
