# Benchmark Report — `BM-0472` (`scylladb/scylladb`)

- **Repository:** [scylladb/scylladb](https://github.com/scylladb/scylladb)
- **Pinned Commit:** [`a4065d8fbc01`](https://github.com/scylladb/scylladb/commit/a4065d8fbc0109201ffbe32377d46c5500c387a9)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:18:40Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 342 |
| **Symbols Indexed** | 3,127 |
| **Graph Edges** | 10,444 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,900 ms (3.90 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 0 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 5 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/scylladb/scylladb.git /tmp/repro-BM-0472
smg scan /tmp/repro-BM-0472 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
