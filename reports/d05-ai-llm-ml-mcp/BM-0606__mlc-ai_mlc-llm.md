# Benchmark Report — `BM-0606` (`mlc-ai/mlc-llm`)

- **Repository:** [mlc-ai/mlc-llm](https://github.com/mlc-ai/mlc-llm)
- **Pinned Commit:** [`ca6274826acd`](https://github.com/mlc-ai/mlc-llm/commit/ca6274826acda36fc87c9f40218a8819318ff6bb)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W5`, `W5-D05-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:41:38Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 20 |
| **Symbols Indexed** | 192 |
| **Graph Edges** | 100 |
| **Entry Routes** | 13 |
| **Wall-Clock Duration** | 465 ms (0.47 s) |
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
git clone --depth 1 https://github.com/mlc-ai/mlc-llm.git /tmp/repro-BM-0606
smg scan /tmp/repro-BM-0606 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
