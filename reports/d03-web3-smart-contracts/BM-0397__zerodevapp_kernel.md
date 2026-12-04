# Benchmark Report — `BM-0397` (`zerodevapp/kernel`)

- **Repository:** [zerodevapp/kernel](https://github.com/zerodevapp/kernel)
- **Pinned Commit:** [`c960b42d2ed4`](https://github.com/zerodevapp/kernel/commit/c960b42d2ed4adb0d5328f6e762962debdf8e57a)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W5`, `W5-D03-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:06:12Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 165 |
| **Symbols Indexed** | 26 |
| **Graph Edges** | 18 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,225 ms (2.23 s) |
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
| `SMG-WEB3-ACCESS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/zerodevapp/kernel.git /tmp/repro-BM-0397
smg scan /tmp/repro-BM-0397 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
