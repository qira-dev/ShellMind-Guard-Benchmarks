# Benchmark Report — `BM-0614` (`browser-use/browser-use`)

- **Repository:** [browser-use/browser-use](https://github.com/browser-use/browser-use)
- **Pinned Commit:** [`f109c3840bbb`](https://github.com/browser-use/browser-use/commit/f109c3840bbbc707277928d5ffc0b3d3626f261b)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W5`, `W5-D05-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:43:46Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 47 |
| **Symbols Indexed** | 856 |
| **Graph Edges** | 1,210 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,051 ms (1.05 s) |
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
git clone --depth 1 https://github.com/browser-use/browser-use.git /tmp/repro-BM-0614
smg scan /tmp/repro-BM-0614 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
