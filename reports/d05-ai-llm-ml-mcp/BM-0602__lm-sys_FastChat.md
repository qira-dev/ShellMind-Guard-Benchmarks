# Benchmark Report — `BM-0602` (`lm-sys/FastChat`)

- **Repository:** [lm-sys/FastChat](https://github.com/lm-sys/FastChat)
- **Pinned Commit:** [`587d5cfa1609`](https://github.com/lm-sys/FastChat/commit/587d5cfa1609a43d192cedb8441cac3c17db105d)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W5`, `W5-D05-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:41:02Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 70 |
| **Symbols Indexed** | 599 |
| **Graph Edges** | 495 |
| **Entry Routes** | 74 |
| **Wall-Clock Duration** | 1,100 ms (1.10 s) |
| **Total Findings** | **14** |
| **Confirmed / Heuristic** | 3 / 11 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 7 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CMDI-001` | 7 |
| `SMG-ENG-LEAK` | 4 |
| `SMG-AI-PICKLE-RCE` | 2 |
| `SMG-AI-TORCH-PICKLE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/lm-sys/FastChat.git /tmp/repro-BM-0602
smg scan /tmp/repro-BM-0602 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
