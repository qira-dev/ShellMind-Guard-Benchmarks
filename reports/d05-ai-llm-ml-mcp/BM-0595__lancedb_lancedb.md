# Benchmark Report — `BM-0595` (`lancedb/lancedb`)

- **Repository:** [lancedb/lancedb](https://github.com/lancedb/lancedb)
- **Pinned Commit:** [`768d7a33a32f`](https://github.com/lancedb/lancedb/commit/768d7a33a32fdc2aca4ad71c993a40e4b51bdead)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:39:32Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 152 |
| **Symbols Indexed** | 3,285 |
| **Graph Edges** | 4,324 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 13,806 ms (13.81 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 3 / 2 |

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
| `SMG-CRYPTO-001` | 2 |
| `SMG-ENG-DEADLOCK` | 2 |
| `SMG-CONC-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/lancedb/lancedb.git /tmp/repro-BM-0595
smg scan /tmp/repro-BM-0595 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
