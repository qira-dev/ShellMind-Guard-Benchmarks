# Benchmark Report — `BM-0599` (`bentoml/BentoML`)

- **Repository:** [bentoml/BentoML](https://github.com/bentoml/BentoML)
- **Pinned Commit:** [`adb91c7c8169`](https://github.com/bentoml/BentoML/commit/adb91c7c8169b00ee04c1f0a804afebe0c845cfd)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-20`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:40:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 204 |
| **Symbols Indexed** | 1,868 |
| **Graph Edges** | 1,531 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,117 ms (2.12 s) |
| **Total Findings** | **26** |
| **Confirmed / Heuristic** | 23 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 20 |
| `HIGH` | 3 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AI-PICKLE-RCE` | 14 |
| `SMG-AI-TORCH-PICKLE` | 3 |
| `SMG-CMDI-DESER` | 3 |
| `SMG-ENG-LEAK` | 3 |
| `SMG-PATH-001` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/bentoml/BentoML.git /tmp/repro-BM-0599
smg scan /tmp/repro-BM-0599 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
