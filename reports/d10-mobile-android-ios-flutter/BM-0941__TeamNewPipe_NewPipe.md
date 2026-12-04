# Benchmark Report — `BM-0941` (`TeamNewPipe/NewPipe`)

- **Repository:** [TeamNewPipe/NewPipe](https://github.com/TeamNewPipe/NewPipe)
- **Pinned Commit:** [`4221c9e2c620`](https://github.com/TeamNewPipe/NewPipe/commit/4221c9e2c6209c6b2e26151abad6ead01bca9609)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W4`, `W4-D10-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:27:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 441 |
| **Symbols Indexed** | 3,872 |
| **Graph Edges** | 9,514 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,779 ms (3.78 s) |
| **Total Findings** | **19** |
| **Confirmed / Heuristic** | 9 / 10 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 4 |
| `MEDIUM` | 11 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-IPC` | 14 |
| `SMG-CMDI-DESER` | 3 |
| `SMG-MOB-STORAGE` | 1 |
| `SMG-SEC-APIKEY` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/TeamNewPipe/NewPipe.git /tmp/repro-BM-0941
smg scan /tmp/repro-BM-0941 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
