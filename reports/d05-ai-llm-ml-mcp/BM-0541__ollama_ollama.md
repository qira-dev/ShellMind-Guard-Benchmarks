# Benchmark Report — `BM-0541` (`ollama/ollama`)

- **Repository:** [ollama/ollama](https://github.com/ollama/ollama)
- **Pinned Commit:** [`e0e730131950`](https://github.com/ollama/ollama/commit/e0e730131950d51c7a75b4381237212d9d1652e1)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W1`, `D05-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:27:18Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 845 |
| **Symbols Indexed** | 8,530 |
| **Graph Edges** | 17,758 |
| **Entry Routes** | 130 |
| **Wall-Clock Duration** | 11,815 ms (11.81 s) |
| **Total Findings** | **60** |
| **Confirmed / Heuristic** | 14 / 46 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 13 |
| `MEDIUM` | 34 |
| `LOW` | 12 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 23 |
| `SMG-CICD-002` | 17 |
| `SMG-AUTH-001` | 5 |
| `SMG-ENG-LEAK` | 3 |
| `SMG-CFG-CORS` | 2 |
| `SMG-CFG-SMUGGLE` | 2 |
| `SMG-CRYPTO-001` | 2 |
| `SMG-CFG-CRYPTO` | 1 |
| `SMG-CFG-DOCKER` | 1 |
| `SMG-ENG-DEADLOCK` | 1 |
| `SMG-ENG-INT` | 1 |
| `SMG-MEM-BOUNDS` | 1 |
| `SMG-PATH-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ollama/ollama.git /tmp/repro-BM-0541
smg scan /tmp/repro-BM-0541 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
