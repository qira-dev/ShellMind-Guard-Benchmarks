# Benchmark Report — `BM-0415` (`Squads-Protocol/v4`)

- **Repository:** [Squads-Protocol/v4](https://github.com/Squads-Protocol/v4)
- **Pinned Commit:** [`3a39735d0c56`](https://github.com/Squads-Protocol/v4/commit/3a39735d0c56249bf2ce4b16b3229d7be87ad55f)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W5`, `W5-D03-21`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:07:43Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 41 |
| **Symbols Indexed** | 154 |
| **Graph Edges** | 69 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 691 ms (0.69 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 8 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 4 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SOL-PDA-NONCANONICAL` | 4 |
| `SMG-WEB3-SOLANA` | 3 |
| `SMG-SOL-ARBITRARY-CPI` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Squads-Protocol/v4.git /tmp/repro-BM-0415
smg scan /tmp/repro-BM-0415 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
