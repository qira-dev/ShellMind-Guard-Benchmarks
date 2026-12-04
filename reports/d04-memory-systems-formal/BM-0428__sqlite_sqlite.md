# Benchmark Report — `BM-0428` (`sqlite/sqlite`)

- **Repository:** [sqlite/sqlite](https://github.com/sqlite/sqlite)
- **Pinned Commit:** [`04f07f095c21`](https://github.com/sqlite/sqlite/commit/04f07f095c21a92bda6308bc5fc9970150f67c13)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W1`, `D04-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:09:35Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 502 |
| **Symbols Indexed** | 9,993 |
| **Graph Edges** | 21,772 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 20,814 ms (20.81 s) |
| **Total Findings** | **331** |
| **Confirmed / Heuristic** | 30 / 301 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 20 |
| `HIGH` | 281 |
| `MEDIUM` | 29 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 260 |
| `SMG-ENG-LEAK` | 32 |
| `SMG-PATH-001` | 20 |
| `SMG-ENG-INT` | 12 |
| `SMG-SQLI-001` | 4 |
| `SMG-CMDI-001` | 1 |
| `SMG-ENG-DEADLOCK` | 1 |
| `SMG-FE-ERR` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/sqlite/sqlite.git /tmp/repro-BM-0428
smg scan /tmp/repro-BM-0428 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
