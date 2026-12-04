# Benchmark Report — `BM-0355` (`rocket-pool/rocketpool`)

- **Repository:** [rocket-pool/rocketpool](https://github.com/rocket-pool/rocketpool)
- **Pinned Commit:** [`fef41a4f7cf9`](https://github.com/rocket-pool/rocketpool/commit/fef41a4f7cf99d7d66313c0ba04deb8ba2dabf88)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W3`, `W3-D03-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:00:04Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 91 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 898 ms (0.90 s) |
| **Total Findings** | **13** |
| **Confirmed / Heuristic** | 13 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 7 |
| `HIGH` | 6 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ACCESS` | 5 |
| `SMG-WEB3-REENTRANCY` | 5 |
| `SMG-WEB3-STORAGE` | 2 |
| `SMG-WEB3-ROUNDING` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/rocket-pool/rocketpool.git /tmp/repro-BM-0355
smg scan /tmp/repro-BM-0355 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
