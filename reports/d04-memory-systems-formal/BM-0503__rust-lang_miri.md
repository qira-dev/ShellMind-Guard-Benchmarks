# Benchmark Report — `BM-0503` (`rust-lang/miri`)

- **Repository:** [rust-lang/miri](https://github.com/rust-lang/miri)
- **Pinned Commit:** [`195a1d6ffc88`](https://github.com/rust-lang/miri/commit/195a1d6ffc887617fbf237fc68b9a50f2fac67e8)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-27`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:23:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 186 |
| **Symbols Indexed** | 2,102 |
| **Graph Edges** | 1,813 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,999 ms (4.00 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 0 / 6 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 6 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 3 |
| `SMG-CRYPTO-001` | 2 |
| `SMG-ENG-INT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/rust-lang/miri.git /tmp/repro-BM-0503
smg scan /tmp/repro-BM-0503 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
