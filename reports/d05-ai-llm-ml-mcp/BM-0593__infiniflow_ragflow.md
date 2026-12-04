# Benchmark Report — `BM-0593` (`infiniflow/ragflow`)

- **Repository:** [infiniflow/ragflow](https://github.com/infiniflow/ragflow)
- **Pinned Commit:** [`89a42372675a`](https://github.com/infiniflow/ragflow/commit/89a42372675afd022de94a415e941e7bbe1200f2)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:39:01Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 3 |
| **Symbols Indexed** | 31 |
| **Graph Edges** | 26 |
| **Entry Routes** | 3 |
| **Wall-Clock Duration** | 182 ms (0.18 s) |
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
git clone --depth 1 https://github.com/infiniflow/ragflow.git /tmp/repro-BM-0593
smg scan /tmp/repro-BM-0593 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
