# Benchmark Report — `BM-0603` (`abetlen/llama-cpp-python`)

- **Repository:** [abetlen/llama-cpp-python](https://github.com/abetlen/llama-cpp-python)
- **Pinned Commit:** [`77fbb5d71901`](https://github.com/abetlen/llama-cpp-python/commit/77fbb5d7190149d20870cd8d73646a5df3e72b05)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W5`, `W5-D05-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:41:06Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 8 |
| **Symbols Indexed** | 46 |
| **Graph Edges** | 27 |
| **Entry Routes** | 7 |
| **Wall-Clock Duration** | 129 ms (0.13 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-CORS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/abetlen/llama-cpp-python.git /tmp/repro-BM-0603
smg scan /tmp/repro-BM-0603 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
