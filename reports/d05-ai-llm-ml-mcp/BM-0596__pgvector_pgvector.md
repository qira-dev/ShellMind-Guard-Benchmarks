# Benchmark Report — `BM-0596` (`pgvector/pgvector`)

- **Repository:** [pgvector/pgvector](https://github.com/pgvector/pgvector)
- **Pinned Commit:** [`a9c15caacf4d`](https://github.com/pgvector/pgvector/commit/a9c15caacf4d6ecdc1cfa4411699002e7239b387)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:39:50Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 31 |
| **Symbols Indexed** | 423 |
| **Graph Edges** | 589 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 811 ms (0.81 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 0 / 9 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 9 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 9 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/pgvector/pgvector.git /tmp/repro-BM-0596
smg scan /tmp/repro-BM-0596 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
