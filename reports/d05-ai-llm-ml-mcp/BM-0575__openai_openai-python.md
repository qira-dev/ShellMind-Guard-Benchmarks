# Benchmark Report — `BM-0575` (`openai/openai-python`)

- **Repository:** [openai/openai-python](https://github.com/openai/openai-python)
- **Pinned Commit:** [`7adbcba52795`](https://github.com/openai/openai-python/commit/7adbcba5279589f3b23028510ac37b1467634ae9)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W3`, `W3-D05-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:36:14Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 2,103 |
| **Symbols Indexed** | 5,257 |
| **Graph Edges** | 5,301 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 18,160 ms (18.16 s) |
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
| `SMG-CRYPTO-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/openai/openai-python.git /tmp/repro-BM-0575
smg scan /tmp/repro-BM-0575 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
