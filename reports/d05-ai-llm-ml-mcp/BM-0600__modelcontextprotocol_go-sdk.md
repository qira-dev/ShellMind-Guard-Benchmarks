# Benchmark Report — `BM-0600` (`modelcontextprotocol/go-sdk`)

- **Repository:** [modelcontextprotocol/go-sdk](https://github.com/modelcontextprotocol/go-sdk)
- **Pinned Commit:** [`e3114cbc2913`](https://github.com/modelcontextprotocol/go-sdk/commit/e3114cbc2913c08cb153f360e5c4d1b1aa29f35d)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-21`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:40:43Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 25 |
| **Symbols Indexed** | 700 |
| **Graph Edges** | 1,322 |
| **Entry Routes** | 7 |
| **Wall-Clock Duration** | 884 ms (0.88 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 5 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 5 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/modelcontextprotocol/go-sdk.git /tmp/repro-BM-0600
smg scan /tmp/repro-BM-0600 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
