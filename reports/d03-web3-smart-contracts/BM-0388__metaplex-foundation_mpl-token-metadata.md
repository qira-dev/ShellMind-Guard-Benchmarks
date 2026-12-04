# Benchmark Report — `BM-0388` (`metaplex-foundation/mpl-token-metadata`)

- **Repository:** [metaplex-foundation/mpl-token-metadata](https://github.com/metaplex-foundation/mpl-token-metadata)
- **Pinned Commit:** [`7ce760f9e010`](https://github.com/metaplex-foundation/mpl-token-metadata/commit/7ce760f9e010cb9819ffd7dd86986a44691bd1f8)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W4`, `W4-D03-20`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:05:26Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 113 |
| **Symbols Indexed** | 377 |
| **Graph Edges** | 183 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,510 ms (2.51 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 6 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SOL-ARBITRARY-CPI` | 6 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/metaplex-foundation/mpl-token-metadata.git /tmp/repro-BM-0388
smg scan /tmp/repro-BM-0388 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
