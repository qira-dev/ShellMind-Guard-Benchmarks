# Benchmark Report — `BM-0550` (`microsoft/autogen`)

- **Repository:** [microsoft/autogen](https://github.com/microsoft/autogen)
- **Pinned Commit:** [`8390985108cb`](https://github.com/microsoft/autogen/commit/8390985108cb1e3881f5f7297765758d8ad2540c)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W2`, `W2-D05-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:31:29Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 239 |
| **Symbols Indexed** | 1,481 |
| **Graph Edges** | 994 |
| **Entry Routes** | 7 |
| **Wall-Clock Duration** | 1,435 ms (1.44 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AI-PICKLE-RCE` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/microsoft/autogen.git /tmp/repro-BM-0550
smg scan /tmp/repro-BM-0550 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
