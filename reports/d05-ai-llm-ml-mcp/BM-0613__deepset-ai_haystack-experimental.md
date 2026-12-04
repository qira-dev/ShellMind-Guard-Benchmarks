# Benchmark Report — `BM-0613` (`deepset-ai/haystack-experimental`)

- **Repository:** [deepset-ai/haystack-experimental](https://github.com/deepset-ai/haystack-experimental)
- **Pinned Commit:** [`ee2d80726f09`](https://github.com/deepset-ai/haystack-experimental/commit/ee2d80726f098e06af696a49a5b194031071b1e5)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W5`, `W5-D05-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:43:41Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 30 |
| **Symbols Indexed** | 84 |
| **Graph Edges** | 58 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 489 ms (0.49 s) |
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
| `SMG-DOS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/deepset-ai/haystack-experimental.git /tmp/repro-BM-0613
smg scan /tmp/repro-BM-0613 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
