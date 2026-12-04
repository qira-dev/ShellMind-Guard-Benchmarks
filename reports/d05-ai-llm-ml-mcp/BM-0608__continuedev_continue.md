# Benchmark Report — `BM-0608` (`continuedev/continue`)

- **Repository:** [continuedev/continue](https://github.com/continuedev/continue)
- **Pinned Commit:** [`5522c6f44ca0`](https://github.com/continuedev/continue/commit/5522c6f44ca0ac3528b37244818fbfa39b5af470)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W5`, `W5-D05-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:41:46Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 171 |
| **Symbols Indexed** | 709 |
| **Graph Edges** | 535 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 1,626 ms (1.63 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 6 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 6 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 4 |
| `SMG-CFG-TLS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/continuedev/continue.git /tmp/repro-BM-0608
smg scan /tmp/repro-BM-0608 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
