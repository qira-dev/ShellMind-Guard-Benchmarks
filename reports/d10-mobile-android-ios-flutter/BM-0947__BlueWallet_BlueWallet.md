# Benchmark Report — `BM-0947` (`BlueWallet/BlueWallet`)

- **Repository:** [BlueWallet/BlueWallet](https://github.com/BlueWallet/BlueWallet)
- **Pinned Commit:** [`7e088c2c31e1`](https://github.com/BlueWallet/BlueWallet/commit/7e088c2c31e1e54eef181a92b48fe2cd139b048f)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W5`, `W5-D10-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:29:11Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 37 |
| **Symbols Indexed** | 636 |
| **Graph Edges** | 688 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 768 ms (0.77 s) |
| **Total Findings** | **13** |
| **Confirmed / Heuristic** | 13 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 13 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-CORS` | 12 |
| `SMG-CFG-CRYPTO` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/BlueWallet/BlueWallet.git /tmp/repro-BM-0947
smg scan /tmp/repro-BM-0947 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
