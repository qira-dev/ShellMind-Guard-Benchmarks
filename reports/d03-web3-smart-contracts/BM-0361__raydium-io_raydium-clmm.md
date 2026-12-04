# Benchmark Report — `BM-0361` (`raydium-io/raydium-clmm`)

- **Repository:** [raydium-io/raydium-clmm](https://github.com/raydium-io/raydium-clmm)
- **Pinned Commit:** [`6d7a0f82d2f2`](https://github.com/raydium-io/raydium-clmm/commit/6d7a0f82d2f293c553c69aaf943377367c6c4cc6)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W3`, `W3-D03-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:00:32Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 70 |
| **Symbols Indexed** | 303 |
| **Graph Edges** | 186 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,708 ms (2.71 s) |
| **Total Findings** | **13** |
| **Confirmed / Heuristic** | 13 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 10 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-SOLANA` | 8 |
| `SMG-SOL-ARBITRARY-CPI` | 3 |
| `SMG-SOL-INIT-IF-NEEDED` | 1 |
| `SMG-SOL-PDA-NONCANONICAL` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/raydium-io/raydium-clmm.git /tmp/repro-BM-0361
smg scan /tmp/repro-BM-0361 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
