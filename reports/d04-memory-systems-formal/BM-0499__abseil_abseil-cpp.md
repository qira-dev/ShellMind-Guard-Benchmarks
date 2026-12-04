# Benchmark Report — `BM-0499` (`abseil/abseil-cpp`)

- **Repository:** [abseil/abseil-cpp](https://github.com/abseil/abseil-cpp)
- **Pinned Commit:** [`f99417bab9d9`](https://github.com/abseil/abseil-cpp/commit/f99417bab9d93329b2304348bb7cb599749299ae)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-23`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:22:41Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 150 |
| **Symbols Indexed** | 1,739 |
| **Graph Edges** | 4,497 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,255 ms (2.25 s) |
| **Total Findings** | **17** |
| **Confirmed / Heuristic** | 2 / 15 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 15 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 17 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/abseil/abseil-cpp.git /tmp/repro-BM-0499
smg scan /tmp/repro-BM-0499 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
