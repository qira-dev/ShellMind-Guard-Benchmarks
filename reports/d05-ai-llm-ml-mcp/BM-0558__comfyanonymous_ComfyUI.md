# Benchmark Report — `BM-0558` (`comfyanonymous/ComfyUI`)

- **Repository:** [comfyanonymous/ComfyUI](https://github.com/comfyanonymous/ComfyUI)
- **Pinned Commit:** [`66c6fd4c0416`](https://github.com/comfyanonymous/ComfyUI/commit/66c6fd4c0416e0db7b2d86df626ee7fb5b6b0d68)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W2`, `W2-D05-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:32:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 429 |
| **Symbols Indexed** | 7,615 |
| **Graph Edges** | 6,336 |
| **Entry Routes** | 35 |
| **Wall-Clock Duration** | 10,892 ms (10.89 s) |
| **Total Findings** | **12** |
| **Confirmed / Heuristic** | 11 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 10 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 7 |
| `SMG-PATH-001` | 2 |
| `SMG-CRYPTO-001` | 1 |
| `SMG-ENG-LEAK` | 1 |
| `SMG-ZIP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/comfyanonymous/ComfyUI.git /tmp/repro-BM-0558
smg scan /tmp/repro-BM-0558 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
