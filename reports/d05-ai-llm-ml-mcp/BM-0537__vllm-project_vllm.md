# Benchmark Report — `BM-0537` (`vllm-project/vllm`)

- **Repository:** [vllm-project/vllm](https://github.com/vllm-project/vllm)
- **Pinned Commit:** [`e83a7cd0880a`](https://github.com/vllm-project/vllm/commit/e83a7cd0880af59aeac496be5c75aa9d4c1d53f4)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W1`, `D05-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:26:34Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 255 |
| **Symbols Indexed** | 1,667 |
| **Graph Edges** | 1,474 |
| **Entry Routes** | 81 |
| **Wall-Clock Duration** | 2,520 ms (2.52 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/vllm-project/vllm.git /tmp/repro-BM-0537
smg scan /tmp/repro-BM-0537 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
