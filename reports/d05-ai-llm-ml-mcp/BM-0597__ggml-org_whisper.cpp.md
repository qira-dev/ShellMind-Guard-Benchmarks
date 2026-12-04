# Benchmark Report — `BM-0597` (`ggml-org/whisper.cpp`)

- **Repository:** [ggml-org/whisper.cpp](https://github.com/ggml-org/whisper.cpp)
- **Pinned Commit:** [`197887742188`](https://github.com/ggml-org/whisper.cpp/commit/197887742188b0ca0368e350b6815e57a80e1375)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B11` (Wave `W4`, `W4-D05-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:39:58Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 757 |
| **Symbols Indexed** | 10,471 |
| **Graph Edges** | 20,075 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 25,888 ms (25.89 s) |
| **Total Findings** | **154** |
| **Confirmed / Heuristic** | 43 / 111 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 39 |
| `HIGH` | 108 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 104 |
| `SMG-ENG-INT` | 37 |
| `SMG-ENG-LEAK` | 6 |
| `SMG-PATH-001` | 4 |
| `SMG-MOB-STORAGE` | 2 |
| `SMG-CMDI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ggml-org/whisper.cpp.git /tmp/repro-BM-0597
smg scan /tmp/repro-BM-0597 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
