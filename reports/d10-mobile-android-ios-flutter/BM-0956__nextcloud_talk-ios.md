# Benchmark Report — `BM-0956` (`nextcloud/talk-ios`)

- **Repository:** [nextcloud/talk-ios](https://github.com/nextcloud/talk-ios)
- **Pinned Commit:** [`9c710fbaa6fa`](https://github.com/nextcloud/talk-ios/commit/9c710fbaa6fa65922363e879c439273e1cbad208)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W5`, `W5-D10-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:30:42Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 412 |
| **Symbols Indexed** | 3,490 |
| **Graph Edges** | 6,111 |
| **Entry Routes** | 16 |
| **Wall-Clock Duration** | 10,614 ms (10.61 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 9 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 2 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-TLS` | 6 |
| `SMG-MOB-STORAGE` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/nextcloud/talk-ios.git /tmp/repro-BM-0956
smg scan /tmp/repro-BM-0956 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
