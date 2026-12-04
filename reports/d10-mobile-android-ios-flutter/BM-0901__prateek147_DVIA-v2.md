# Benchmark Report — `BM-0901` (`prateek147/DVIA-v2`)

- **Repository:** [prateek147/DVIA-v2](https://github.com/prateek147/DVIA-v2)
- **Pinned Commit:** [`96466ab85569`](https://github.com/prateek147/DVIA-v2/commit/96466ab85569dbcd37c69b2d15d22ff666f57031)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W1`, `D10-04`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:20:54Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 185 |
| **Symbols Indexed** | 309 |
| **Graph Edges** | 150 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 7,474 ms (7.47 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-IPC` | 1 |
| `SMG-MOB-TLS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/prateek147/DVIA-v2.git /tmp/repro-BM-0901
smg scan /tmp/repro-BM-0901 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
