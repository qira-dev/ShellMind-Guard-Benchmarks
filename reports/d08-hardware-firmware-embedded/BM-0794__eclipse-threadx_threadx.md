# Benchmark Report — `BM-0794` (`eclipse-threadx/threadx`)

- **Repository:** [eclipse-threadx/threadx](https://github.com/eclipse-threadx/threadx)
- **Pinned Commit:** [`b2868c3d2849`](https://github.com/eclipse-threadx/threadx/commit/b2868c3d2849aab95d04cedcf8885d3f81798c86)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W4`, `W4-D08-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:08:39Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 185 |
| **Symbols Indexed** | 358 |
| **Graph Edges** | 3,049 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 923 ms (0.92 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/eclipse-threadx/threadx.git /tmp/repro-BM-0794
smg scan /tmp/repro-BM-0794 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
