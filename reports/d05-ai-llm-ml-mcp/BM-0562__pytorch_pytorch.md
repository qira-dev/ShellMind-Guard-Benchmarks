# Benchmark Report — `BM-0562` (`pytorch/pytorch`)

- **Repository:** [pytorch/pytorch](https://github.com/pytorch/pytorch)
- **Pinned Commit:** [`0ed244dcadc7`](https://github.com/pytorch/pytorch/commit/0ed244dcadc7581b2139df245bebaf61b42883d0)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W3`, `W3-D05-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:33:59Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 30 |
| **Symbols Indexed** | 603 |
| **Graph Edges** | 473 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,252 ms (1.25 s) |
| **Total Findings** | **15** |
| **Confirmed / Heuristic** | 15 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 15 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CMDI-DESER` | 11 |
| `SMG-AI-TORCH-PICKLE` | 2 |
| `SMG-ZIP-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/pytorch/pytorch.git /tmp/repro-BM-0562
smg scan /tmp/repro-BM-0562 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
