# Benchmark Report — `BM-0557` (`huggingface/safetensors`)

- **Repository:** [huggingface/safetensors](https://github.com/huggingface/safetensors)
- **Pinned Commit:** [`615b0d146c2a`](https://github.com/huggingface/safetensors/commit/615b0d146c2a9265f7fc62dc75393e2d47a1957f)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W2`, `W2-D05-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:32:21Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 77 |
| **Symbols Indexed** | 415 |
| **Graph Edges** | 354 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,921 ms (1.92 s) |
| **Total Findings** | **15** |
| **Confirmed / Heuristic** | 3 / 12 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 12 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 12 |
| `SMG-AI-TORCH-PICKLE` | 2 |
| `SMG-CFG-DOCKER` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/huggingface/safetensors.git /tmp/repro-BM-0557
smg scan /tmp/repro-BM-0557 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
