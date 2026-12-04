# Benchmark Report — `BM-0601` (`lastmile-ai/mcp-agent`)

- **Repository:** [lastmile-ai/mcp-agent](https://github.com/lastmile-ai/mcp-agent)
- **Pinned Commit:** [`f62d84935081`](https://github.com/lastmile-ai/mcp-agent/commit/f62d849350816588b1c6294e7914bbe4d8b84072)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-22`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:40:51Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 352 |
| **Symbols Indexed** | 2,043 |
| **Graph Edges** | 2,275 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,748 ms (3.75 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 3 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 0 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DEP-001` | 4 |
| `SMG-CFG-TLS` | 1 |
| `SMG-CMDI-DESER` | 1 |
| `SMG-ZIP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/lastmile-ai/mcp-agent.git /tmp/repro-BM-0601
smg scan /tmp/repro-BM-0601 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
