# Benchmark Report — `BM-0400` (`paradigmxyz/reth`)

- **Repository:** [paradigmxyz/reth](https://github.com/paradigmxyz/reth)
- **Pinned Commit:** [`e8dbfd2f01fd`](https://github.com/paradigmxyz/reth/commit/e8dbfd2f01fdd05ecf721eb48ecb1f5c61280b16)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W5`, `W5-D03-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:06:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 39 |
| **Symbols Indexed** | 473 |
| **Graph Edges** | 413 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,615 ms (1.61 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 3 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CONC-DEADLOCK` | 2 |
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/paradigmxyz/reth.git /tmp/repro-BM-0400
smg scan /tmp/repro-BM-0400 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
