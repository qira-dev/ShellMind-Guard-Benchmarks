# Benchmark Report — `BM-0539` (`run-llama/llama_index`)

- **Repository:** [run-llama/llama_index](https://github.com/run-llama/llama_index)
- **Pinned Commit:** [`abf5e30743f8`](https://github.com/run-llama/llama_index/commit/abf5e30743f8c2c46fce69c9a935091e10423fb9)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W1`, `D05-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:27:03Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 553 |
| **Symbols Indexed** | 3,280 |
| **Graph Edges** | 2,115 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,821 ms (2.82 s) |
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
git clone --depth 1 https://github.com/run-llama/llama_index.git /tmp/repro-BM-0539
smg scan /tmp/repro-BM-0539 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
