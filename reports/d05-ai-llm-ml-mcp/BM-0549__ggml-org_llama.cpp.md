# Benchmark Report — `BM-0549` (`ggml-org/llama.cpp`)

- **Repository:** [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- **Pinned Commit:** [`8b8de44c287a`](https://github.com/ggml-org/llama.cpp/commit/8b8de44c287ae2390adbb7a6d7e251f514602c43)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W2`, `W2-D05-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:30:36Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,637 |
| **Symbols Indexed** | 18,870 |
| **Graph Edges** | 79,381 |
| **Entry Routes** | 70 |
| **Wall-Clock Duration** | 42,038 ms (42.04 s) |
| **Total Findings** | **221** |
| **Confirmed / Heuristic** | 54 / 167 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 38 |
| `HIGH` | 127 |
| `MEDIUM` | 18 |
| `LOW` | 38 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 111 |
| `SMG-FE-ERR` | 43 |
| `SMG-ENG-INT` | 34 |
| `SMG-ENG-LEAK` | 9 |
| `SMG-ENG-DEADLOCK` | 8 |
| `SMG-DEP-001` | 5 |
| `SMG-SSRF-001` | 3 |
| `SMG-CMDI-001` | 2 |
| `SMG-FE-MSG` | 2 |
| `SMG-PATH-001` | 2 |
| `SMG-MOB-STORAGE` | 1 |
| `SMG-XSS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ggml-org/llama.cpp.git /tmp/repro-BM-0549
smg scan /tmp/repro-BM-0549 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
