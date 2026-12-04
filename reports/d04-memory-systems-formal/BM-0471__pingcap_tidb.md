# Benchmark Report — `BM-0471` (`pingcap/tidb`)

- **Repository:** [pingcap/tidb](https://github.com/pingcap/tidb)
- **Pinned Commit:** [`86e528b330bf`](https://github.com/pingcap/tidb/commit/86e528b330bf0df5a8f9fcc2f7099b992f5ee022)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:18:32Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 65 |
| **Symbols Indexed** | 1,008 |
| **Graph Edges** | 1,449 |
| **Entry Routes** | 120 |
| **Wall-Clock Duration** | 2,622 ms (2.62 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 1 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 1 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/pingcap/tidb.git /tmp/repro-BM-0471
smg scan /tmp/repro-BM-0471 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
