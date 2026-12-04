# Benchmark Report — `BM-0538` (`langchain-ai/langchain`)

- **Repository:** [langchain-ai/langchain](https://github.com/langchain-ai/langchain)
- **Pinned Commit:** [`92755211c7b9`](https://github.com/langchain-ai/langchain/commit/92755211c7b991226b0ff42dfdfffce1b5c7968f)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W1`, `D05-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:26:41Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,681 |
| **Symbols Indexed** | 4,883 |
| **Graph Edges** | 2,140 |
| **Entry Routes** | 6 |
| **Wall-Clock Duration** | 9,916 ms (9.92 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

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
| `SMG-SQLI-MASS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/langchain-ai/langchain.git /tmp/repro-BM-0538
smg scan /tmp/repro-BM-0538 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
