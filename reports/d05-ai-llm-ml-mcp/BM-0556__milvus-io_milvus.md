# Benchmark Report — `BM-0556` (`milvus-io/milvus`)

- **Repository:** [milvus-io/milvus](https://github.com/milvus-io/milvus)
- **Pinned Commit:** [`11a6b62cfede`](https://github.com/milvus-io/milvus/commit/11a6b62cfede93f188ff8f64c7bd2a62b26152cf)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W2`, `W2-D05-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:32:12Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 151 |
| **Symbols Indexed** | 2,944 |
| **Graph Edges** | 3,990 |
| **Entry Routes** | 85 |
| **Wall-Clock Duration** | 5,000 ms (5.00 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 1 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 2 |
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/milvus-io/milvus.git /tmp/repro-BM-0556
smg scan /tmp/repro-BM-0556 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
