# Benchmark Report — `BM-0567` (`streamlit/streamlit`)

- **Repository:** [streamlit/streamlit](https://github.com/streamlit/streamlit)
- **Pinned Commit:** [`0f821338aba7`](https://github.com/streamlit/streamlit/commit/0f821338aba7273e1a7b924456f1c71bbe555f27)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W3`, `W3-D05-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:34:40Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 22 |
| **Symbols Indexed** | 334 |
| **Graph Edges** | 368 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 539 ms (0.54 s) |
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
git clone --depth 1 https://github.com/streamlit/streamlit.git /tmp/repro-BM-0567
smg scan /tmp/repro-BM-0567 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
