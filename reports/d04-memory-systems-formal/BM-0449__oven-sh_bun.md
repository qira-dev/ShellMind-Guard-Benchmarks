# Benchmark Report — `BM-0449` (`oven-sh/bun`)

- **Repository:** [oven-sh/bun](https://github.com/oven-sh/bun)
- **Pinned Commit:** [`05c7ade89a11`](https://github.com/oven-sh/bun/commit/05c7ade89a11e148c552ef8cb0089462aebea68d)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W2`, `W2-D04-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:14:31Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,072 |
| **Symbols Indexed** | 3,414 |
| **Graph Edges** | 4,070 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 10,715 ms (10.71 s) |
| **Total Findings** | **40** |
| **Confirmed / Heuristic** | 8 / 32 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 30 |
| `MEDIUM` | 5 |
| `LOW` | 4 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 23 |
| `SMG-DEP-001` | 4 |
| `SMG-FE-TABNAB` | 4 |
| `SMG-ENG-LEAK` | 3 |
| `SMG-FE-ERR` | 2 |
| `SMG-PATH-001` | 2 |
| `SMG-DOS-001` | 1 |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/oven-sh/bun.git /tmp/repro-BM-0449
smg scan /tmp/repro-BM-0449 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
