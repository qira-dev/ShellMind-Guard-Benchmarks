# Benchmark Report — `BM-0574` (`anthropics/anthropic-sdk-python`)

- **Repository:** [anthropics/anthropic-sdk-python](https://github.com/anthropics/anthropic-sdk-python)
- **Pinned Commit:** [`002aeffc6647`](https://github.com/anthropics/anthropic-sdk-python/commit/002aeffc6647e6980d34c7107f71862017fd30ff)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W3`, `W3-D05-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:35:54Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 3,357 |
| **Symbols Indexed** | 5,086 |
| **Graph Edges** | 7,145 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 15,276 ms (15.28 s) |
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
git clone --depth 1 https://github.com/anthropics/anthropic-sdk-python.git /tmp/repro-BM-0574
smg scan /tmp/repro-BM-0574 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
