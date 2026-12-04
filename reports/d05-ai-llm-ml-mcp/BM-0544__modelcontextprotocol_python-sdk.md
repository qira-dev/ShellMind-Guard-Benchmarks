# Benchmark Report — `BM-0544` (`modelcontextprotocol/python-sdk`)

- **Repository:** [modelcontextprotocol/python-sdk](https://github.com/modelcontextprotocol/python-sdk)
- **Pinned Commit:** [`77001c96f950`](https://github.com/modelcontextprotocol/python-sdk/commit/77001c96f9507be0f4d009b83210a384a5e08bda)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W1`, `D05-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:28:07Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 699 |
| **Symbols Indexed** | 2,451 |
| **Graph Edges** | 1,666 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,056 ms (4.06 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 1 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 4 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DOS-001` | 2 |
| `SMG-CMDI-001` | 1 |
| `SMG-SSRF-REDIRECT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/modelcontextprotocol/python-sdk.git /tmp/repro-BM-0544
smg scan /tmp/repro-BM-0544 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
