# Benchmark Report — `BM-0548` (`sgl-project/sglang`)

- **Repository:** [sgl-project/sglang](https://github.com/sgl-project/sglang)
- **Pinned Commit:** [`da7c54001d73`](https://github.com/sgl-project/sglang/commit/da7c54001d73095cbdc9411fe95207eb220127d8)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W2`, `W2-D05-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:29:21Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 3,075 |
| **Symbols Indexed** | 40,297 |
| **Graph Edges** | 31,383 |
| **Entry Routes** | 75 |
| **Wall-Clock Duration** | 57,485 ms (57.48 s) |
| **Total Findings** | **62** |
| **Confirmed / Heuristic** | 51 / 11 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 32 |
| `HIGH` | 25 |
| `MEDIUM` | 5 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AI-PICKLE-RCE` | 20 |
| `SMG-CRYPTO-001` | 7 |
| `SMG-CFG-CRYPTO` | 6 |
| `SMG-CMDI-DESER` | 6 |
| `SMG-AI-TORCH-PICKLE` | 5 |
| `SMG-AI-REMOTE-CODE` | 4 |
| `SMG-ENG-LEAK` | 4 |
| `SMG-MEM-BOUNDS` | 3 |
| `SMG-CFG-TLS` | 2 |
| `SMG-AI-001` | 1 |
| `SMG-AUTH-001` | 1 |
| `SMG-CFG-CORS` | 1 |
| `SMG-CFG-XXE` | 1 |
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/sgl-project/sglang.git /tmp/repro-BM-0548
smg scan /tmp/repro-BM-0548 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
