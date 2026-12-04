# Benchmark Report — `BM-0389` (`metaplex-foundation/mpl-bubblegum`)

- **Repository:** [metaplex-foundation/mpl-bubblegum](https://github.com/metaplex-foundation/mpl-bubblegum)
- **Pinned Commit:** [`2fe6575c1710`](https://github.com/metaplex-foundation/mpl-bubblegum/commit/2fe6575c1710aaa34c970c3230b85807face417a)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W4`, `W4-D03-21`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:05:33Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 38 |
| **Symbols Indexed** | 197 |
| **Graph Edges** | 52 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 979 ms (0.98 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 7 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 7 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-SOLANA` | 9 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/metaplex-foundation/mpl-bubblegum.git /tmp/repro-BM-0389
smg scan /tmp/repro-BM-0389 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
