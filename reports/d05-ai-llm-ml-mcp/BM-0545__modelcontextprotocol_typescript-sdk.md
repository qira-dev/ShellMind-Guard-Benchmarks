# Benchmark Report — `BM-0545` (`modelcontextprotocol/typescript-sdk`)

- **Repository:** [modelcontextprotocol/typescript-sdk](https://github.com/modelcontextprotocol/typescript-sdk)
- **Pinned Commit:** [`5ee54ee30ddc`](https://github.com/modelcontextprotocol/typescript-sdk/commit/5ee54ee30ddc00a914a3d981880f87fdce0e6246)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W1`, `D05-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:28:16Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 791 |
| **Symbols Indexed** | 2,074 |
| **Graph Edges** | 2,441 |
| **Entry Routes** | 30 |
| **Wall-Clock Duration** | 4,181 ms (4.18 s) |
| **Total Findings** | **18** |
| **Confirmed / Heuristic** | 13 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 11 |
| `MEDIUM` | 1 |
| `LOW` | 3 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-CORS` | 3 |
| `SMG-FE-ERR` | 3 |
| `SMG-MCP-TOOL-POISONING` | 3 |
| `SMG-SSRF-REDIRECT` | 2 |
| `SMG-AUTH-001` | 1 |
| `SMG-CFG-CRYPTO` | 1 |
| `SMG-CFG-PROTO` | 1 |
| `SMG-CICD-002` | 1 |
| `SMG-CRYPTO-001` | 1 |
| `SMG-SSRF-001` | 1 |
| `SMG-STATE-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/modelcontextprotocol/typescript-sdk.git /tmp/repro-BM-0545
smg scan /tmp/repro-BM-0545 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
