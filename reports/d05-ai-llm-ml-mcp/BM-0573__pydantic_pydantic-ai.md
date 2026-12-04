# Benchmark Report — `BM-0573` (`pydantic/pydantic-ai`)

- **Repository:** [pydantic/pydantic-ai](https://github.com/pydantic/pydantic-ai)
- **Pinned Commit:** [`2f7048fc121d`](https://github.com/pydantic/pydantic-ai/commit/2f7048fc121d9965c97bf2717263ece1a8cbddd7)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W3`, `W3-D05-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:35:33Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 536 |
| **Symbols Indexed** | 10,316 |
| **Graph Edges** | 11,135 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 15,607 ms (15.61 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 1 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DOS-001` | 2 |
| `SMG-SQLI-MASS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/pydantic/pydantic-ai.git /tmp/repro-BM-0573
smg scan /tmp/repro-BM-0573 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
