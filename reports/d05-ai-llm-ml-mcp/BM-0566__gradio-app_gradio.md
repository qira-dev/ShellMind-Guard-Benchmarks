# Benchmark Report — `BM-0566` (`gradio-app/gradio`)

- **Repository:** [gradio-app/gradio](https://github.com/gradio-app/gradio)
- **Pinned Commit:** [`e68854a38114`](https://github.com/gradio-app/gradio/commit/e68854a38114e6cc3b02ac8729258fddc0506681)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W3`, `W3-D05-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:34:29Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 244 |
| **Symbols Indexed** | 2,059 |
| **Graph Edges** | 1,871 |
| **Entry Routes** | 77 |
| **Wall-Clock Duration** | 3,647 ms (3.65 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 3 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 8 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CSRF-001` | 4 |
| `SMG-AUTH-001` | 1 |
| `SMG-CFG-TLS` | 1 |
| `SMG-CRYPTO-001` | 1 |
| `SMG-DOS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/gradio-app/gradio.git /tmp/repro-BM-0566
smg scan /tmp/repro-BM-0566 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
