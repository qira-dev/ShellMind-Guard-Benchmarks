# Benchmark Report — `BM-0578` (`modelcontextprotocol/rust-sdk`)

- **Repository:** [modelcontextprotocol/rust-sdk](https://github.com/modelcontextprotocol/rust-sdk)
- **Pinned Commit:** [`372577232ebb`](https://github.com/modelcontextprotocol/rust-sdk/commit/372577232ebb7402d6de132cb3c8e26a7f5cf483)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W3`, `W3-D05-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:36:50Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 70 |
| **Symbols Indexed** | 1,931 |
| **Graph Edges** | 1,834 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 6,283 ms (6.28 s) |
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
git clone --depth 1 https://github.com/modelcontextprotocol/rust-sdk.git /tmp/repro-BM-0578
smg scan /tmp/repro-BM-0578 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
