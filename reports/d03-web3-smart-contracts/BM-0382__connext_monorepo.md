# Benchmark Report — `BM-0382` (`connext/monorepo`)

- **Repository:** [connext/monorepo](https://github.com/connext/monorepo)
- **Pinned Commit:** [`7758e62037bb`](https://github.com/connext/monorepo/commit/7758e62037bba281b8844c37831bde0b838edd36)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W4`, `W4-D03-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:04:58Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 45 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 447 ms (0.45 s) |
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
| `SMG-WEB3-ORACLE-STALE` | 1 |
| `SMG-WEB3-STORAGE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/connext/monorepo.git /tmp/repro-BM-0382
smg scan /tmp/repro-BM-0382 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
