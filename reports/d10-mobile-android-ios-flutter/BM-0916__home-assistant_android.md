# Benchmark Report — `BM-0916` (`home-assistant/android`)

- **Repository:** [home-assistant/android](https://github.com/home-assistant/android)
- **Pinned Commit:** [`f0e71ae4e8d6`](https://github.com/home-assistant/android/commit/f0e71ae4e8d675ba8e4bcffa48b8d65c7e5eb2cc)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W3`, `W3-D10-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:23:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 788 |
| **Symbols Indexed** | 4,217 |
| **Graph Edges** | 5,710 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,147 ms (5.15 s) |
| **Total Findings** | **41** |
| **Confirmed / Heuristic** | 37 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 23 |
| `MEDIUM` | 18 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-IPC` | 37 |
| `SMG-MOB-TLS` | 2 |
| `SMG-ENG-LEAK` | 1 |
| `SMG-MOB-STORAGE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/home-assistant/android.git /tmp/repro-BM-0916
smg scan /tmp/repro-BM-0916 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
