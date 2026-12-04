# Benchmark Report — `BM-0577` (`github/github-mcp-server`)

- **Repository:** [github/github-mcp-server](https://github.com/github/github-mcp-server)
- **Pinned Commit:** [`0f01201313c2`](https://github.com/github/github-mcp-server/commit/0f01201313c2858dd127010aa04262747054463c)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W3`, `W3-D05-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:36:40Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 91 |
| **Symbols Indexed** | 1,099 |
| **Graph Edges** | 2,561 |
| **Entry Routes** | 14 |
| **Wall-Clock Duration** | 4,507 ms (4.51 s) |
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
git clone --depth 1 https://github.com/github/github-mcp-server.git /tmp/repro-BM-0577
smg scan /tmp/repro-BM-0577 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
