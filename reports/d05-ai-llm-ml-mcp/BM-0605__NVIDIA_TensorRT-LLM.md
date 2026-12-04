# Benchmark Report — `BM-0605` (`NVIDIA/TensorRT-LLM`)

- **Repository:** [NVIDIA/TensorRT-LLM](https://github.com/NVIDIA/TensorRT-LLM)
- **Pinned Commit:** [`22ff3d318d2c`](https://github.com/NVIDIA/TensorRT-LLM/commit/22ff3d318d2c9b0bc3322ccd7784a18a6992ca93)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W5`, `W5-D05-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:41:16Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 102 |
| **Symbols Indexed** | 1,875 |
| **Graph Edges** | 1,880 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 3,293 ms (3.29 s) |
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
git clone --depth 1 https://github.com/NVIDIA/TensorRT-LLM.git /tmp/repro-BM-0605
smg scan /tmp/repro-BM-0605 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
