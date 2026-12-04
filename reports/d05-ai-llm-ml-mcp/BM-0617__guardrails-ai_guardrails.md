# Benchmark Report — `BM-0617` (`guardrails-ai/guardrails`)

- **Repository:** [guardrails-ai/guardrails](https://github.com/guardrails-ai/guardrails)
- **Pinned Commit:** [`06d0ff2c5f9b`](https://github.com/guardrails-ai/guardrails/commit/06d0ff2c5f9bcb493d976b76f885e37e41ce845d)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W5`, `W5-D05-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:44:14Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 179 |
| **Symbols Indexed** | 835 |
| **Graph Edges** | 724 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,677 ms (1.68 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-JWT-LOGIC` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/guardrails-ai/guardrails.git /tmp/repro-BM-0617
smg scan /tmp/repro-BM-0617 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
