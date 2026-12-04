# Benchmark Report — `BM-0377` (`morpho-org/metamorpho`)

- **Repository:** [morpho-org/metamorpho](https://github.com/morpho-org/metamorpho)
- **Pinned Commit:** [`61fb1561456c`](https://github.com/morpho-org/metamorpho/commit/61fb1561456c4c154da3f9aa56c9300e075b7704)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W4`, `W4-D03-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:04:36Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 20 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,827 ms (2.83 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ACCESS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/morpho-org/metamorpho.git /tmp/repro-BM-0377
smg scan /tmp/repro-BM-0377 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
