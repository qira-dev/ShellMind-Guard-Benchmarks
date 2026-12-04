# Benchmark Report — `BM-0604` (`vllm-project/aibrix`)

- **Repository:** [vllm-project/aibrix](https://github.com/vllm-project/aibrix)
- **Pinned Commit:** [`1ec8682d404d`](https://github.com/vllm-project/aibrix/commit/1ec8682d404deaf47f2b4b336824fcbc775cf619)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W5`, `W5-D05-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:41:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 133 |
| **Symbols Indexed** | 1,398 |
| **Graph Edges** | 1,909 |
| **Entry Routes** | 27 |
| **Wall-Clock Duration** | 2,382 ms (2.38 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 3 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/vllm-project/aibrix.git /tmp/repro-BM-0604
smg scan /tmp/repro-BM-0604 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
