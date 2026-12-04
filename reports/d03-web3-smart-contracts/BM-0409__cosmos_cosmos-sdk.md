# Benchmark Report — `BM-0409` (`cosmos/cosmos-sdk`)

- **Repository:** [cosmos/cosmos-sdk](https://github.com/cosmos/cosmos-sdk)
- **Pinned Commit:** [`2fd06f187676`](https://github.com/cosmos/cosmos-sdk/commit/2fd06f187676264b358c3b25a250479edd0200c9)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W5`, `W5-D03-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:07:19Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 115 |
| **Symbols Indexed** | 700 |
| **Graph Edges** | 535 |
| **Entry Routes** | 4 |
| **Wall-Clock Duration** | 917 ms (0.92 s) |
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
git clone --depth 1 https://github.com/cosmos/cosmos-sdk.git /tmp/repro-BM-0409
smg scan /tmp/repro-BM-0409 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
