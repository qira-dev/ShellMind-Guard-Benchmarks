# Benchmark Report — `BM-0402` (`NethermindEth/nethermind`)

- **Repository:** [NethermindEth/nethermind](https://github.com/NethermindEth/nethermind)
- **Pinned Commit:** [`ff61c0d67314`](https://github.com/NethermindEth/nethermind/commit/ff61c0d67314193fb431fef2ad17dcfab70e9e46)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W5`, `W5-D03-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:06:43Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 237 |
| **Symbols Indexed** | 1,649 |
| **Graph Edges** | 2,410 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,802 ms (3.80 s) |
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
git clone --depth 1 https://github.com/NethermindEth/nethermind.git /tmp/repro-BM-0402
smg scan /tmp/repro-BM-0402 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
