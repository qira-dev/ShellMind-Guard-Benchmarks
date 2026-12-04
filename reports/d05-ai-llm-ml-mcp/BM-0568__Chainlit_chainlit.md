# Benchmark Report — `BM-0568` (`Chainlit/chainlit`)

- **Repository:** [Chainlit/chainlit](https://github.com/Chainlit/chainlit)
- **Pinned Commit:** [`190ea74239d9`](https://github.com/Chainlit/chainlit/commit/190ea74239d9e84b26e7c91bc2882dd038942564)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W3`, `W3-D05-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:34:44Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 89 |
| **Symbols Indexed** | 746 |
| **Graph Edges** | 433 |
| **Entry Routes** | 38 |
| **Wall-Clock Duration** | 1,318 ms (1.32 s) |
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
git clone --depth 1 https://github.com/Chainlit/chainlit.git /tmp/repro-BM-0568
smg scan /tmp/repro-BM-0568 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
