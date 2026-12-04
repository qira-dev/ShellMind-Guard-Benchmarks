# Benchmark Report — `BM-0491` (`apache/httpd`)

- **Repository:** [apache/httpd](https://github.com/apache/httpd)
- **Pinned Commit:** [`464fdab85e80`](https://github.com/apache/httpd/commit/464fdab85e804550f52318e3d9b6f2507278922b)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:21:38Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 132 |
| **Symbols Indexed** | 2,212 |
| **Graph Edges** | 2,626 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,022 ms (3.02 s) |
| **Total Findings** | **35** |
| **Confirmed / Heuristic** | 6 / 29 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 29 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 35 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/apache/httpd.git /tmp/repro-BM-0491
smg scan /tmp/repro-BM-0491 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
