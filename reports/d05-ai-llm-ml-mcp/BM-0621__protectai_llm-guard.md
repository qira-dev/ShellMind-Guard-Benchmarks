# Benchmark Report — `BM-0621` (`protectai/llm-guard`)

- **Repository:** [protectai/llm-guard](https://github.com/protectai/llm-guard)
- **Pinned Commit:** [`168c1034ffdb`](https://github.com/protectai/llm-guard/commit/168c1034ffdb33837e7ae6fd6a16b80567c1be03)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W5`, `W5-D05-20`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:44:39Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 159 |
| **Symbols Indexed** | 350 |
| **Graph Edges** | 129 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 442 ms (0.44 s) |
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
git clone --depth 1 https://github.com/protectai/llm-guard.git /tmp/repro-BM-0621
smg scan /tmp/repro-BM-0621 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
