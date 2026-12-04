# Benchmark Report — `BM-0586` (`langchain-ai/langgraph`)

- **Repository:** [langchain-ai/langgraph](https://github.com/langchain-ai/langgraph)
- **Pinned Commit:** [`7ad8cdad86f1`](https://github.com/langchain-ai/langgraph/commit/7ad8cdad86f12631f6531fddbd4091eca8b0f3c1)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:38:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 79 |
| **Symbols Indexed** | 1,015 |
| **Graph Edges** | 758 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,314 ms (1.31 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/langchain-ai/langgraph.git /tmp/repro-BM-0586
smg scan /tmp/repro-BM-0586 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
