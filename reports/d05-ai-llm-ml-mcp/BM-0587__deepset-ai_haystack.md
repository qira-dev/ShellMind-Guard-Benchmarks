# Benchmark Report — `BM-0587` (`deepset-ai/haystack`)

- **Repository:** [deepset-ai/haystack](https://github.com/deepset-ai/haystack)
- **Pinned Commit:** [`9ed16e372d84`](https://github.com/deepset-ai/haystack/commit/9ed16e372d84b4f4238b438a81b8ccc36a1a8eea)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:38:16Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 135 |
| **Symbols Indexed** | 878 |
| **Graph Edges** | 768 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,825 ms (1.82 s) |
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
git clone --depth 1 https://github.com/deepset-ai/haystack.git /tmp/repro-BM-0587
smg scan /tmp/repro-BM-0587 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
