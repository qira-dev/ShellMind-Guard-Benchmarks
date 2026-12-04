# Benchmark Report — `BM-0467` (`fmtlib/fmt`)

- **Repository:** [fmtlib/fmt](https://github.com/fmtlib/fmt)
- **Pinned Commit:** [`b7ce15c2de9b`](https://github.com/fmtlib/fmt/commit/b7ce15c2de9bc444e2ce75c9bb41220e1d74fc4f)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:17:51Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 20 |
| **Symbols Indexed** | 725 |
| **Graph Edges** | 1,593 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,743 ms (2.74 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/fmtlib/fmt.git /tmp/repro-BM-0467
smg scan /tmp/repro-BM-0467 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
