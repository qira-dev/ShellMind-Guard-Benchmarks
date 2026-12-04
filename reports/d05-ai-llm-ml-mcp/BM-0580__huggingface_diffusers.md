# Benchmark Report — `BM-0580` (`huggingface/diffusers`)

- **Repository:** [huggingface/diffusers](https://github.com/huggingface/diffusers)
- **Pinned Commit:** [`f982295e2833`](https://github.com/huggingface/diffusers/commit/f982295e2833b737f19b48de06cf1311aafb7462)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:37:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 542 |
| **Symbols Indexed** | 5,222 |
| **Graph Edges** | 3,578 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 20,318 ms (20.32 s) |
| **Total Findings** | **16** |
| **Confirmed / Heuristic** | 16 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 16 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CMDI-DESER` | 7 |
| `SMG-AI-TORCH-PICKLE` | 5 |
| `SMG-AI-001` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/huggingface/diffusers.git /tmp/repro-BM-0580
smg scan /tmp/repro-BM-0580 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
