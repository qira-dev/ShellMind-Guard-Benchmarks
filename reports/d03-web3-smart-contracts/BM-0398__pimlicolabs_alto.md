# Benchmark Report — `BM-0398` (`pimlicolabs/alto`)

- **Repository:** [pimlicolabs/alto](https://github.com/pimlicolabs/alto)
- **Pinned Commit:** [`2fef849bce64`](https://github.com/pimlicolabs/alto/commit/2fef849bce646e8139846d5ff0cc0c5b4612db7f)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W5`, `W5-D03-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:06:21Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 180 |
| **Symbols Indexed** | 580 |
| **Graph Edges** | 602 |
| **Entry Routes** | 5 |
| **Wall-Clock Duration** | 2,722 ms (2.72 s) |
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
| `SMG-WEB3-ACCESS` | 6 |
| `SMG-CRYPTO-001` | 2 |
| `SMG-WEB3-STORAGE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/pimlicolabs/alto.git /tmp/repro-BM-0398
smg scan /tmp/repro-BM-0398 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
