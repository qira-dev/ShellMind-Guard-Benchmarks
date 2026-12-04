# Benchmark Report — `BM-0585` (`huggingface/smolagents`)

- **Repository:** [huggingface/smolagents](https://github.com/huggingface/smolagents)
- **Pinned Commit:** [`628ee5c0cba8`](https://github.com/huggingface/smolagents/commit/628ee5c0cba8f778d2032a16a050d72d174b88ac)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:38:04Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 21 |
| **Symbols Indexed** | 468 |
| **Graph Edges** | 420 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,344 ms (1.34 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 4 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AI-PICKLE-RCE` | 3 |
| `SMG-CFG-XXE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/huggingface/smolagents.git /tmp/repro-BM-0585
smg scan /tmp/repro-BM-0585 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
