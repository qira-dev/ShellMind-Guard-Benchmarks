# Benchmark Report — `BM-0616` (`jina-ai/reader`)

- **Repository:** [jina-ai/reader](https://github.com/jina-ai/reader)
- **Pinned Commit:** [`a9c8d46c1e4f`](https://github.com/jina-ai/reader/commit/a9c8d46c1e4f8a2f4a4fe19e0f154c115d2aa974)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W5`, `W5-D05-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:44:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 3 |
| **Symbols Indexed** | 55 |
| **Graph Edges** | 61 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 556 ms (0.56 s) |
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
| `SMG-DOS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/jina-ai/reader.git /tmp/repro-BM-0616
smg scan /tmp/repro-BM-0616 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
