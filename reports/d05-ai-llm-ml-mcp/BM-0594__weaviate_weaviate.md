# Benchmark Report — `BM-0594` (`weaviate/weaviate`)

- **Repository:** [weaviate/weaviate](https://github.com/weaviate/weaviate)
- **Pinned Commit:** [`9878f9ba447b`](https://github.com/weaviate/weaviate/commit/9878f9ba447b0c3ebdac18f89794e613c38853c5)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:39:04Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 659 |
| **Symbols Indexed** | 6,367 |
| **Graph Edges** | 8,051 |
| **Entry Routes** | 101 |
| **Wall-Clock Duration** | 22,913 ms (22.91 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-JWT-LOGIC` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/weaviate/weaviate.git /tmp/repro-BM-0594
smg scan /tmp/repro-BM-0594 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
