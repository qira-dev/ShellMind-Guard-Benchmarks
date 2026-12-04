# Benchmark Report — `BM-0551` (`Significant-Gravitas/AutoGPT`)

- **Repository:** [Significant-Gravitas/AutoGPT](https://github.com/Significant-Gravitas/AutoGPT)
- **Pinned Commit:** [`835eab3dfeda`](https://github.com/Significant-Gravitas/AutoGPT/commit/835eab3dfedacd392c73bd48cbdee6ef4187d926)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W2`, `W2-D05-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:31:33Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 130 |
| **Symbols Indexed** | 761 |
| **Graph Edges** | 504 |
| **Entry Routes** | 12 |
| **Wall-Clock Duration** | 696 ms (0.70 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-DOCKER` | 1 |
| `SMG-ZIP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Significant-Gravitas/AutoGPT.git /tmp/repro-BM-0551
smg scan /tmp/repro-BM-0551 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
