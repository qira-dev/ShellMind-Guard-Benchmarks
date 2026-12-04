# Benchmark Report — `BM-0552` (`langgenius/dify`)

- **Repository:** [langgenius/dify](https://github.com/langgenius/dify)
- **Pinned Commit:** [`409314a4a152`](https://github.com/langgenius/dify/commit/409314a4a15236276b18f6aa7ed895695569f5d0)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W2`, `W2-D05-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:31:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,061 |
| **Symbols Indexed** | 7,250 |
| **Graph Edges** | 5,467 |
| **Entry Routes** | 16 |
| **Wall-Clock Duration** | 9,551 ms (9.55 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 3 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 4 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SSRF-REDIRECT` | 2 |
| `SMG-CFG-CRYPTO` | 1 |
| `SMG-DOS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/langgenius/dify.git /tmp/repro-BM-0552
smg scan /tmp/repro-BM-0552 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
