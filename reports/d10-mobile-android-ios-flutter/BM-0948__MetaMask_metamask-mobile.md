# Benchmark Report — `BM-0948` (`MetaMask/metamask-mobile`)

- **Repository:** [MetaMask/metamask-mobile](https://github.com/MetaMask/metamask-mobile)
- **Pinned Commit:** [`02603d737d40`](https://github.com/MetaMask/metamask-mobile/commit/02603d737d4096bae3f8958d322af94475ff4708)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W5`, `W5-D10-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:29:14Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 851 |
| **Symbols Indexed** | 2,966 |
| **Graph Edges** | 3,049 |
| **Entry Routes** | 33 |
| **Wall-Clock Duration** | 4,630 ms (4.63 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 1 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-CRYPTO` | 1 |
| `SMG-DOS-001` | 1 |
| `SMG-FE-ERR` | 1 |
| `SMG-STATE-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/MetaMask/metamask-mobile.git /tmp/repro-BM-0948
smg scan /tmp/repro-BM-0948 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
