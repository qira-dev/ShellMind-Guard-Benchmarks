# Benchmark Report — `BM-0565` (`scikit-learn/scikit-learn`)

- **Repository:** [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn)
- **Pinned Commit:** [`5f8d767e4c65`](https://github.com/scikit-learn/scikit-learn/commit/5f8d767e4c65cf91f55486738ddbed226d71c7db)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W3`, `W3-D05-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:34:21Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 90 |
| **Symbols Indexed** | 867 |
| **Graph Edges** | 1,054 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,792 ms (1.79 s) |
| **Total Findings** | **16** |
| **Confirmed / Heuristic** | 16 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 16 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AI-PICKLE-RCE` | 16 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/scikit-learn/scikit-learn.git /tmp/repro-BM-0565
smg scan /tmp/repro-BM-0565 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
