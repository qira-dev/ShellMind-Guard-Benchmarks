# Benchmark Report — `BM-0946` (`cake-tech/cake_wallet`)

- **Repository:** [cake-tech/cake_wallet](https://github.com/cake-tech/cake_wallet)
- **Pinned Commit:** [`e622eccf87ff`](https://github.com/cake-tech/cake_wallet/commit/e622eccf87ff9180d6f15bc1b493ceac7f6d5ae8)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W5`, `W5-D10-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:29:06Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 102 |
| **Symbols Indexed** | 447 |
| **Graph Edges** | 388 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 629 ms (0.63 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/cake-tech/cake_wallet.git /tmp/repro-BM-0946
smg scan /tmp/repro-BM-0946 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
