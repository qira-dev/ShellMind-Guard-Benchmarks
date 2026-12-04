# Benchmark Report — `BM-0582` (`huggingface/peft`)

- **Repository:** [huggingface/peft](https://github.com/huggingface/peft)
- **Pinned Commit:** [`26d926a3353b`](https://github.com/huggingface/peft/commit/26d926a3353b6cea05be12a2ff457d352c5bc3b2)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:37:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 257 |
| **Symbols Indexed** | 2,183 |
| **Graph Edges** | 5,823 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 6,797 ms (6.80 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 4 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CMDI-DESER` | 2 |
| `SMG-AI-001` | 1 |
| `SMG-AI-TORCH-PICKLE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/huggingface/peft.git /tmp/repro-BM-0582
smg scan /tmp/repro-BM-0582 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
