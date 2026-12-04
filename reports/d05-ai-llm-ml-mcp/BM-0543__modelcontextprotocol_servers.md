# Benchmark Report — `BM-0543` (`modelcontextprotocol/servers`)

- **Repository:** [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers)
- **Pinned Commit:** [`b502fd9fc711`](https://github.com/modelcontextprotocol/servers/commit/b502fd9fc711de7285977396db3b8a732d1c9f64)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W1`, `D05-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:28:00Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 258 |
| **Symbols Indexed** | 1,282 |
| **Graph Edges** | 1,492 |
| **Entry Routes** | 6 |
| **Wall-Clock Duration** | 2,583 ms (2.58 s) |
| **Total Findings** | **13** |
| **Confirmed / Heuristic** | 0 / 13 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 4 |
| `MEDIUM` | 9 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 9 |
| `SMG-DEP-001` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/modelcontextprotocol/servers.git /tmp/repro-BM-0543
smg scan /tmp/repro-BM-0543 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
