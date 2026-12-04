# Benchmark Report — `BM-0411` (`celestiaorg/celestia-app`)

- **Repository:** [celestiaorg/celestia-app](https://github.com/celestiaorg/celestia-app)
- **Pinned Commit:** [`eeb1ebef5288`](https://github.com/celestiaorg/celestia-app/commit/eeb1ebef5288a28bffb07957ba0fb5ebf2b0ef42)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W5`, `W5-D03-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:07:28Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 26 |
| **Symbols Indexed** | 90 |
| **Graph Edges** | 79 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,256 ms (1.26 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DOS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/celestiaorg/celestia-app.git /tmp/repro-BM-0411
smg scan /tmp/repro-BM-0411 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
