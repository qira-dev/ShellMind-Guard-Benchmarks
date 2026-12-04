# Benchmark Report — `BM-0554` (`qdrant/qdrant`)

- **Repository:** [qdrant/qdrant](https://github.com/qdrant/qdrant)
- **Pinned Commit:** [`0e7061a7ad2e`](https://github.com/qdrant/qdrant/commit/0e7061a7ad2e0660ca7507ad154eb2e95e6f51c6)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W2`, `W2-D05-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:32:02Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 129 |
| **Symbols Indexed** | 1,216 |
| **Graph Edges** | 1,785 |
| **Entry Routes** | 101 |
| **Wall-Clock Duration** | 1,617 ms (1.62 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 1 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/qdrant/qdrant.git /tmp/repro-BM-0554
smg scan /tmp/repro-BM-0554 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
