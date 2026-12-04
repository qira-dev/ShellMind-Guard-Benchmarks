# Benchmark Report — `BM-0447` (`pola-rs/polars`)

- **Repository:** [pola-rs/polars](https://github.com/pola-rs/polars)
- **Pinned Commit:** [`bb50785ef016`](https://github.com/pola-rs/polars/commit/bb50785ef016b8eddbf5c637c9ee31761558aab8)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W2`, `W2-D04-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:14:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 522 |
| **Symbols Indexed** | 7,562 |
| **Graph Edges** | 17,968 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,943 ms (5.94 s) |
| **Total Findings** | **158** |
| **Confirmed / Heuristic** | 131 / 27 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 158 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 153 |
| `SMG-ENG-INT` | 3 |
| `SMG-CRYPTO-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/pola-rs/polars.git /tmp/repro-BM-0447
smg scan /tmp/repro-BM-0447 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
