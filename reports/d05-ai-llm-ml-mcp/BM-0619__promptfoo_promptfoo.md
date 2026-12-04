# Benchmark Report — `BM-0619` (`promptfoo/promptfoo`)

- **Repository:** [promptfoo/promptfoo](https://github.com/promptfoo/promptfoo)
- **Pinned Commit:** [`f132784e55c3`](https://github.com/promptfoo/promptfoo/commit/f132784e55c3196477446520868f376a97845864)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W5`, `W5-D05-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:44:28Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 236 |
| **Symbols Indexed** | 929 |
| **Graph Edges** | 1,349 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,985 ms (2.98 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 0 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-STATE-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/promptfoo/promptfoo.git /tmp/repro-BM-0619
smg scan /tmp/repro-BM-0619 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
