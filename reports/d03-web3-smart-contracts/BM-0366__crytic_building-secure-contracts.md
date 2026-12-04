# Benchmark Report — `BM-0366` (`crytic/building-secure-contracts`)

- **Repository:** [crytic/building-secure-contracts](https://github.com/crytic/building-secure-contracts)
- **Pinned Commit:** [`0e679905ce33`](https://github.com/crytic/building-secure-contracts/commit/0e679905ce336d81b1eade9cfe924011e9073339)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W3`, `W3-D03-20`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:03:54Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 7 |
| **Symbols Indexed** | 21 |
| **Graph Edges** | 6 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 299 ms (0.30 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/crytic/building-secure-contracts.git /tmp/repro-BM-0366
smg scan /tmp/repro-BM-0366 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
