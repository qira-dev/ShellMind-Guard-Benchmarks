# Benchmark Report — `BM-0583` (`huggingface/tokenizers`)

- **Repository:** [huggingface/tokenizers](https://github.com/huggingface/tokenizers)
- **Pinned Commit:** [`e8becf21167e`](https://github.com/huggingface/tokenizers/commit/e8becf21167e657c2dcd8c6335f9a52754431495)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:37:56Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 2 |
| **Symbols Indexed** | 10 |
| **Graph Edges** | 2 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 312 ms (0.31 s) |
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
git clone --depth 1 https://github.com/huggingface/tokenizers.git /tmp/repro-BM-0583
smg scan /tmp/repro-BM-0583 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
