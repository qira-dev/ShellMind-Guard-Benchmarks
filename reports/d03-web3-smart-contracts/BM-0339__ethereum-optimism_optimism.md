# Benchmark Report — `BM-0339` (`ethereum-optimism/optimism`)

- **Repository:** [ethereum-optimism/optimism](https://github.com/ethereum-optimism/optimism)
- **Pinned Commit:** [`ec99716f5fd7`](https://github.com/ethereum-optimism/optimism/commit/ec99716f5fd7df67d6aa214366c3e0f3b0d4e52d)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W2`, `W2-D03-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:58:24Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 159 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,363 ms (1.36 s) |
| **Total Findings** | **18** |
| **Confirmed / Heuristic** | 18 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 7 |
| `HIGH` | 11 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ACCESS` | 13 |
| `SMG-WEB3-REENTRANCY` | 3 |
| `SMG-WEB3-ROUNDING` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ethereum-optimism/optimism.git /tmp/repro-BM-0339
smg scan /tmp/repro-BM-0339 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
