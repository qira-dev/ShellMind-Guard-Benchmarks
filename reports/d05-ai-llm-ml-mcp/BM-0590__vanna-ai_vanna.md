# Benchmark Report — `BM-0590` (`vanna-ai/vanna`)

- **Repository:** [vanna-ai/vanna](https://github.com/vanna-ai/vanna)
- **Pinned Commit:** [`365d0617c1a4`](https://github.com/vanna-ai/vanna/commit/365d0617c1a4567ffee1b19b40c27feb4206bfcf)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:38:42Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 283 |
| **Symbols Indexed** | 1,344 |
| **Graph Edges** | 1,176 |
| **Entry Routes** | 38 |
| **Wall-Clock Duration** | 3,009 ms (3.01 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AI-PICKLE-RCE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/vanna-ai/vanna.git /tmp/repro-BM-0590
smg scan /tmp/repro-BM-0590 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
