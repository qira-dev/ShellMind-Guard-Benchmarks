# Benchmark Report — `BM-0919` (`duckduckgo/Android`)

- **Repository:** [duckduckgo/Android](https://github.com/duckduckgo/Android)
- **Pinned Commit:** [`318c0890d8ba`](https://github.com/duckduckgo/Android/commit/318c0890d8ba6c57536f3bc847357df4844eef91)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W3`, `W3-D10-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:24:07Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,105 |
| **Symbols Indexed** | 7,764 |
| **Graph Edges** | 11,178 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 9,657 ms (9.66 s) |
| **Total Findings** | **26** |
| **Confirmed / Heuristic** | 16 / 10 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 14 |
| `MEDIUM` | 7 |
| `LOW` | 5 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-IPC` | 15 |
| `SMG-FE-ERR` | 7 |
| `SMG-FE-MSG` | 2 |
| `SMG-ENG-LEAK` | 1 |
| `SMG-MOB-STORAGE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/duckduckgo/Android.git /tmp/repro-BM-0919
smg scan /tmp/repro-BM-0919 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
