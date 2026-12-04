# Benchmark Report — `BM-0561` (`openai/openai-agents-python`)

- **Repository:** [openai/openai-agents-python](https://github.com/openai/openai-agents-python)
- **Pinned Commit:** [`050b5b2a93da`](https://github.com/openai/openai-agents-python/commit/050b5b2a93da8cd3f320cc9c9fc6fc2eceae42a0)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W2`, `W2-D05-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:33:46Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 317 |
| **Symbols Indexed** | 5,213 |
| **Graph Edges** | 7,718 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 8,626 ms (8.63 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 1 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CRYPTO-001` | 1 |
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/openai/openai-agents-python.git /tmp/repro-BM-0561
smg scan /tmp/repro-BM-0561 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
