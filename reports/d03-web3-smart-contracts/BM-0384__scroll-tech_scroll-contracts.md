# Benchmark Report — `BM-0384` (`scroll-tech/scroll-contracts`)

- **Repository:** [scroll-tech/scroll-contracts](https://github.com/scroll-tech/scroll-contracts)
- **Pinned Commit:** [`34e1e8035169`](https://github.com/scroll-tech/scroll-contracts/commit/34e1e8035169b8cd8870881a9faadd349e87428d)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W4`, `W4-D03-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:05:10Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 59 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,317 ms (1.32 s) |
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
| `SMG-WEB3-ACCESS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/scroll-tech/scroll-contracts.git /tmp/repro-BM-0384
smg scan /tmp/repro-BM-0384 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
