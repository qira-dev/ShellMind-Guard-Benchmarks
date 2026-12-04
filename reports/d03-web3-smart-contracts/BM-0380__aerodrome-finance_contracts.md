# Benchmark Report — `BM-0380` (`aerodrome-finance/contracts`)

- **Repository:** [aerodrome-finance/contracts](https://github.com/aerodrome-finance/contracts)
- **Pinned Commit:** [`1ba30815bba6`](https://github.com/aerodrome-finance/contracts/commit/1ba30815bba620f7e9faa34769ffd00c214c9b82)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W4`, `W4-D03-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:04:50Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 62 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 646 ms (0.65 s) |
| **Total Findings** | **10** |
| **Confirmed / Heuristic** | 10 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 10 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ACCESS` | 4 |
| `SMG-WEB3-REPLAY` | 4 |
| `SMG-WEB3-ROUNDING` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/aerodrome-finance/contracts.git /tmp/repro-BM-0380
smg scan /tmp/repro-BM-0380 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
