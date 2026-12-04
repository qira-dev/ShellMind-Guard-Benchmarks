# Benchmark Report — `BM-0332` (`gmx-io/gmx-synthetics`)

- **Repository:** [gmx-io/gmx-synthetics](https://github.com/gmx-io/gmx-synthetics)
- **Pinned Commit:** [`a85ea3491c19`](https://github.com/gmx-io/gmx-synthetics/commit/a85ea3491c19c93bb4b5a002d9b358fb769b7849)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B06` (Wave `W2`, `W2-D03-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:57:56Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 314 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,492 ms (1.49 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 3 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ACCESS` | 2 |
| `SMG-WEB3-ORACLE-STALE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/gmx-io/gmx-synthetics.git /tmp/repro-BM-0332
smg scan /tmp/repro-BM-0332 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
