# Benchmark Report — `BM-0500` (`boostorg/beast`)

- **Repository:** [boostorg/beast](https://github.com/boostorg/beast)
- **Pinned Commit:** [`94fc9398f64b`](https://github.com/boostorg/beast/commit/94fc9398f64bf049195e0d9ec5be8a7602c660fb)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-24`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:22:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 86 |
| **Symbols Indexed** | 847 |
| **Graph Edges** | 1,335 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 787 ms (0.79 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 0 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/boostorg/beast.git /tmp/repro-BM-0500
smg scan /tmp/repro-BM-0500 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
