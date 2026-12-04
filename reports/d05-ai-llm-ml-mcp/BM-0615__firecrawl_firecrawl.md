# Benchmark Report — `BM-0615` (`firecrawl/firecrawl`)

- **Repository:** [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl)
- **Pinned Commit:** [`60e708c9588c`](https://github.com/firecrawl/firecrawl/commit/60e708c9588cdd027f24cd1b6de29abc0c6c3cb0)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W5`, `W5-D05-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:43:51Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 226 |
| **Symbols Indexed** | 1,573 |
| **Graph Edges** | 2,477 |
| **Entry Routes** | 38 |
| **Wall-Clock Duration** | 12,107 ms (12.11 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-STATE-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/firecrawl/firecrawl.git /tmp/repro-BM-0615
smg scan /tmp/repro-BM-0615 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
