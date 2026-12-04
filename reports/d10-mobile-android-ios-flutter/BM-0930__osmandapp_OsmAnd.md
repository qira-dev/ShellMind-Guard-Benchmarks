# Benchmark Report — `BM-0930` (`osmandapp/OsmAnd`)

- **Repository:** [osmandapp/OsmAnd](https://github.com/osmandapp/OsmAnd)
- **Pinned Commit:** [`b3ddb97b9ddb`](https://github.com/osmandapp/OsmAnd/commit/b3ddb97b9ddbddef266be9beba5eefc2cac55337)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W4`, `W4-D10-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:25:46Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 3,136 |
| **Symbols Indexed** | 38,061 |
| **Graph Edges** | 195,038 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 46,735 ms (46.73 s) |
| **Total Findings** | **117** |
| **Confirmed / Heuristic** | 104 / 13 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 76 |
| `MEDIUM` | 37 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MOB-STORAGE` | 69 |
| `SMG-MOB-IPC` | 30 |
| `SMG-ENG-LEAK` | 10 |
| `SMG-PATH-001` | 3 |
| `SMG-MOB-TLS` | 2 |
| `SMG-ZIP-001` | 2 |
| `SMG-CFG-TLS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/osmandapp/OsmAnd.git /tmp/repro-BM-0930
smg scan /tmp/repro-BM-0930 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
