# Benchmark Report — `BM-0560` (`ray-project/ray`)

- **Repository:** [ray-project/ray](https://github.com/ray-project/ray)
- **Pinned Commit:** [`8485badaff86`](https://github.com/ray-project/ray/commit/8485badaff86665e5220a046523a8be2247bf42d)
- **Domain:** `D05` — AI, LLM, ML & MCP Security
- **Batch / Wave Origin:** `B10` (Wave `W2`, `W2-D05-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:33:32Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 543 |
| **Symbols Indexed** | 4,268 |
| **Graph Edges** | 2,893 |
| **Entry Routes** | 103 |
| **Wall-Clock Duration** | 7,038 ms (7.04 s) |
| **Total Findings** | **59** |
| **Confirmed / Heuristic** | 46 / 13 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 33 |
| `HIGH` | 9 |
| `MEDIUM` | 9 |
| `LOW` | 8 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AI-PICKLE-RCE` | 32 |
| `SMG-FE-ERR` | 6 |
| `SMG-FE-TABNAB` | 6 |
| `SMG-API-001` | 3 |
| `SMG-ENG-LEAK` | 3 |
| `SMG-ENG-DEADLOCK` | 2 |
| `SMG-PATH-001` | 2 |
| `SMG-CFG-CORS` | 1 |
| `SMG-CSRF-001` | 1 |
| `SMG-DEP-001` | 1 |
| `SMG-SEC-ENV` | 1 |
| `SMG-ZIP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ray-project/ray.git /tmp/repro-BM-0560
smg scan /tmp/repro-BM-0560 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
