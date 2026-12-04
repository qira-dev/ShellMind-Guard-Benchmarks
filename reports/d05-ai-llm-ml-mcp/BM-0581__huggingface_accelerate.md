# Benchmark Report — `BM-0581` (`huggingface/accelerate`)

- **Repository:** [huggingface/accelerate](https://github.com/huggingface/accelerate)
- **Pinned Commit:** [`bcc1fe6c8a53`](https://github.com/huggingface/accelerate/commit/bcc1fe6c8a53945effd3987caf6ee2069148ae84)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:37:38Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 67 |
| **Symbols Indexed** | 1,108 |
| **Graph Edges** | 979 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,266 ms (3.27 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 6 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CMDI-DESER` | 3 |
| `SMG-AI-PICKLE-RCE` | 2 |
| `SMG-AI-TORCH-PICKLE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/huggingface/accelerate.git /tmp/repro-BM-0581
smg scan /tmp/repro-BM-0581 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
