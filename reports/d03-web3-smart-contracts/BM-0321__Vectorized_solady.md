# Benchmark Report — `BM-0321` (`Vectorized/solady`)

- **Repository:** [Vectorized/solady](https://github.com/Vectorized/solady)
- **Pinned Commit:** [`ca783f241435`](https://github.com/Vectorized/solady/commit/ca783f241435e5c4662b0175a1fae58f8cf7e3c5)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W1`, `D03-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:56:22Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 303 |
| **Symbols Indexed** | 78 |
| **Graph Edges** | 132 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,739 ms (3.74 s) |
| **Total Findings** | **22** |
| **Confirmed / Heuristic** | 11 / 11 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 9 |
| `HIGH` | 2 |
| `MEDIUM` | 11 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 12 |
| `SMG-WEB3-ACCESS` | 9 |
| `SMG-WEB3-REPLAY` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Vectorized/solady.git /tmp/repro-BM-0321
smg scan /tmp/repro-BM-0321 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
