# Benchmark Report — `BM-0925` (`matrix-org/matrix-android-sdk2`)

- **Repository:** [matrix-org/matrix-android-sdk2](https://github.com/matrix-org/matrix-android-sdk2)
- **Pinned Commit:** [`9af37dfa3785`](https://github.com/matrix-org/matrix-android-sdk2/commit/9af37dfa3785ab79eb138568dcad17a8a6438239)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W3`, `W3-D10-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:24:59Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,546 |
| **Symbols Indexed** | 4,712 |
| **Graph Edges** | 7,207 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,547 ms (3.55 s) |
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
git clone --depth 1 https://github.com/matrix-org/matrix-android-sdk2.git /tmp/repro-BM-0925
smg scan /tmp/repro-BM-0925 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
