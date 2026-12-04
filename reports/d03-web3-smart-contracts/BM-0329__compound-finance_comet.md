# Benchmark Report — `BM-0329` (`compound-finance/comet`)

- **Repository:** [compound-finance/comet](https://github.com/compound-finance/comet)
- **Pinned Commit:** [`f766f51583c2`](https://github.com/compound-finance/comet/commit/f766f51583c23acc33b2a7824654ef2029a96804)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W2`, `W2-D03-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:57:38Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 547 |
| **Symbols Indexed** | 980 |
| **Graph Edges** | 1,694 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,562 ms (3.56 s) |
| **Total Findings** | **20** |
| **Confirmed / Heuristic** | 12 / 8 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 12 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ORACLE-STALE` | 8 |
| `SMG-CICD-002` | 6 |
| `SMG-FE-ERR` | 2 |
| `SMG-DEP-001` | 1 |
| `SMG-WEB3-ACCESS` | 1 |
| `SMG-WEB3-FLASHLOAN-AUTH` | 1 |
| `SMG-WEB3-REPLAY` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/compound-finance/comet.git /tmp/repro-BM-0329
smg scan /tmp/repro-BM-0329 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
