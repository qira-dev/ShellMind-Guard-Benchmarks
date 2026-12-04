# Benchmark Report — `BM-0317` (`Uniswap/v4-core`)

- **Repository:** [Uniswap/v4-core](https://github.com/Uniswap/v4-core)
- **Pinned Commit:** [`bea7f6d1c11c`](https://github.com/Uniswap/v4-core/commit/bea7f6d1c11cd5dc4f0d5151ffa37a1c239feee6)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W1`, `D03-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:55:54Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 173 |
| **Symbols Indexed** | 4 |
| **Graph Edges** | 3 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 716 ms (0.72 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SEC-ENV` | 1 |
| `SMG-WEB3-ACCESS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Uniswap/v4-core.git /tmp/repro-BM-0317
smg scan /tmp/repro-BM-0317 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
