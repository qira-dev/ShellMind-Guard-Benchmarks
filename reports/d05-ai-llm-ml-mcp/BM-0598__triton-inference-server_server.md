# Benchmark Report — `BM-0598` (`triton-inference-server/server`)

- **Repository:** [triton-inference-server/server](https://github.com/triton-inference-server/server)
- **Pinned Commit:** [`51a9a9b250df`](https://github.com/triton-inference-server/server/commit/51a9a9b250dfd45df5890d0571391fe54c3aac47)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-19`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:40:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 55 |
| **Symbols Indexed** | 653 |
| **Graph Edges** | 962 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,641 ms (1.64 s) |
| **Total Findings** | **10** |
| **Confirmed / Heuristic** | 8 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 7 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 8 |
| `SMG-MEM-BOUNDS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/triton-inference-server/server.git /tmp/repro-BM-0598
smg scan /tmp/repro-BM-0598 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
