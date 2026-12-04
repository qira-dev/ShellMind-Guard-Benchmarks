# Benchmark Report — `BM-0940` (`CatimaLoyalty/Android`)

- **Repository:** [CatimaLoyalty/Android](https://github.com/CatimaLoyalty/Android)
- **Pinned Commit:** [`59863039ae6a`](https://github.com/CatimaLoyalty/Android/commit/59863039ae6a4aea70ce1067e8b2e96f639491da)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W4`, `W4-D10-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:27:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 85 |
| **Symbols Indexed** | 665 |
| **Graph Edges** | 1,271 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 790 ms (0.79 s) |
| **Total Findings** | **20** |
| **Confirmed / Heuristic** | 16 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 15 |
| `MEDIUM` | 5 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-STORAGE` | 13 |
| `SMG-MOB-IPC` | 4 |
| `SMG-ENG-LEAK` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/CatimaLoyalty/Android.git /tmp/repro-BM-0940
smg scan /tmp/repro-BM-0940 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
