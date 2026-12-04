# Benchmark Report — `BM-0913` (`AppFlowy-IO/AppFlowy`)

- **Repository:** [AppFlowy-IO/AppFlowy](https://github.com/AppFlowy-IO/AppFlowy)
- **Pinned Commit:** [`8fcee27d9bd9`](https://github.com/AppFlowy-IO/AppFlowy/commit/8fcee27d9bd93aad4ee0191d5d8d915d6a9a4e93)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W2`, `W2-D10-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:22:38Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,524 |
| **Symbols Indexed** | 8,949 |
| **Graph Edges** | 17,324 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 9,704 ms (9.70 s) |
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
git clone --depth 1 https://github.com/AppFlowy-IO/AppFlowy.git /tmp/repro-BM-0913
smg scan /tmp/repro-BM-0913 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
