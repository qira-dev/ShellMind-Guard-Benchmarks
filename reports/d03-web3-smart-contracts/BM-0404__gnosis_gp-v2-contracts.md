# Benchmark Report — `BM-0404` (`gnosis/gp-v2-contracts`)

- **Repository:** [gnosis/gp-v2-contracts](https://github.com/gnosis/gp-v2-contracts)
- **Pinned Commit:** [`16e23ec37384`](https://github.com/gnosis/gp-v2-contracts/commit/16e23ec37384d63dc51f9e1878a0084c5645f1ef)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W5`, `W5-D03-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:06:57Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 41 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 206 ms (0.21 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ACCESS` | 1 |
| `SMG-WEB3-UUPS-UNINIT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/gnosis/gp-v2-contracts.git /tmp/repro-BM-0404
smg scan /tmp/repro-BM-0404 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
