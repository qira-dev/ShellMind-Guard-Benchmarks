# Benchmark Report — `BM-0540` (`huggingface/transformers`)

- **Repository:** [huggingface/transformers](https://github.com/huggingface/transformers)
- **Pinned Commit:** [`08641c5b43af`](https://github.com/huggingface/transformers/commit/08641c5b43aff7e606734299c606e3a62171bc5f)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W1`, `D05-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:27:14Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 29 |
| **Symbols Indexed** | 358 |
| **Graph Edges** | 198 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 745 ms (0.74 s) |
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
git clone --depth 1 https://github.com/huggingface/transformers.git /tmp/repro-BM-0540
smg scan /tmp/repro-BM-0540 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
