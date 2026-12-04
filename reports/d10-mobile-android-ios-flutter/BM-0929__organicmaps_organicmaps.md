# Benchmark Report — `BM-0929` (`organicmaps/organicmaps`)

- **Repository:** [organicmaps/organicmaps](https://github.com/organicmaps/organicmaps)
- **Pinned Commit:** [`ef850143dabe`](https://github.com/organicmaps/organicmaps/commit/ef850143dabedf884f4c17d5674fa49569cee09f)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W4`, `W4-D10-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:25:31Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,418 |
| **Symbols Indexed** | 4,667 |
| **Graph Edges** | 6,555 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,836 ms (5.84 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 4 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-TLS` | 2 |
| `SMG-MOB-IPC` | 1 |
| `SMG-MOB-STORAGE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/organicmaps/organicmaps.git /tmp/repro-BM-0929
smg scan /tmp/repro-BM-0929 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
