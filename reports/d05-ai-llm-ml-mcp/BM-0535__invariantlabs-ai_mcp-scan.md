# Benchmark Report — `BM-0535` (`invariantlabs-ai/mcp-scan`)

- **Repository:** [invariantlabs-ai/mcp-scan](https://github.com/invariantlabs-ai/mcp-scan)
- **Pinned Commit:** [`3ad54a3ed8e6`](https://github.com/invariantlabs-ai/mcp-scan/commit/3ad54a3ed8e6f5314e8417633401a06602150b3a)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W1`, `D05-03`)
- **Target Category:** `benchmark`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:26:10Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 148 |
| **Symbols Indexed** | 1,174 |
| **Graph Edges** | 1,281 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,613 ms (1.61 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 3 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 0 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 2 |
| `SMG-MCP-TOOL-POISONING` | 2 |
| `SMG-CMDI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/invariantlabs-ai/mcp-scan.git /tmp/repro-BM-0535
smg scan /tmp/repro-BM-0535 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
