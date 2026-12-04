# Benchmark Report — `BM-0564` (`onnx/onnx`)

- **Repository:** [onnx/onnx](https://github.com/onnx/onnx)
- **Pinned Commit:** [`91dcfd61f7c6`](https://github.com/onnx/onnx/commit/91dcfd61f7c6069f1dcacdd6d38c90fbab17d877)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W3`, `W3-D05-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:34:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 713 |
| **Symbols Indexed** | 3,493 |
| **Graph Edges** | 6,223 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 6,785 ms (6.79 s) |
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
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/onnx/onnx.git /tmp/repro-BM-0564
smg scan /tmp/repro-BM-0564 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
