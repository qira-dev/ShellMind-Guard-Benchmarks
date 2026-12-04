# Benchmark Report — `BM-0482` (`glfw/glfw`)

- **Repository:** [glfw/glfw](https://github.com/glfw/glfw)
- **Pinned Commit:** [`92dcf4ce74f2`](https://github.com/glfw/glfw/commit/92dcf4ce74f2e2554a98fea09be7c705c17daa5a)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:20:15Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 53 |
| **Symbols Indexed** | 791 |
| **Graph Edges** | 1,051 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,168 ms (2.17 s) |
| **Total Findings** | **19** |
| **Confirmed / Heuristic** | 18 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 18 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 19 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/glfw/glfw.git /tmp/repro-BM-0482
smg scan /tmp/repro-BM-0482 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
