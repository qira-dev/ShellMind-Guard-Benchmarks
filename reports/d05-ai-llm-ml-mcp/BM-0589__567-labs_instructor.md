# Benchmark Report — `BM-0589` (`567-labs/instructor`)

- **Repository:** [567-labs/instructor](https://github.com/567-labs/instructor)
- **Pinned Commit:** [`b01fff4e01ec`](https://github.com/567-labs/instructor/commit/b01fff4e01ecab2bdcea6ad24e795bc3f549b89d)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:38:33Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 216 |
| **Symbols Indexed** | 1,075 |
| **Graph Edges** | 1,300 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,286 ms (5.29 s) |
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
git clone --depth 1 https://github.com/567-labs/instructor.git /tmp/repro-BM-0589
smg scan /tmp/repro-BM-0589 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
