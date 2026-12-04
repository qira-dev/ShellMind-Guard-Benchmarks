# Benchmark Report — `BM-0401` (`ethereum/go-ethereum`)

- **Repository:** [ethereum/go-ethereum](https://github.com/ethereum/go-ethereum)
- **Pinned Commit:** [`3addfb1b5b04`](https://github.com/ethereum/go-ethereum/commit/3addfb1b5b0475c2a8af14bbb88bdb9f860382c8)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W5`, `W5-D03-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:06:35Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 56 |
| **Symbols Indexed** | 885 |
| **Graph Edges** | 1,516 |
| **Entry Routes** | 6 |
| **Wall-Clock Duration** | 931 ms (0.93 s) |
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
git clone --depth 1 https://github.com/ethereum/go-ethereum.git /tmp/repro-BM-0401
smg scan /tmp/repro-BM-0401 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
