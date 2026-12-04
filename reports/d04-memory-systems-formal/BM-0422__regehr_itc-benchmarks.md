# Benchmark Report — `BM-0422` (`regehr/itc-benchmarks`)

- **Repository:** [regehr/itc-benchmarks](https://github.com/regehr/itc-benchmarks)
- **Pinned Commit:** [`7bfb56a941dd`](https://github.com/regehr/itc-benchmarks/commit/7bfb56a941dd030e302be4cd775eddd4a4decd17)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W1`, `D04-02`)
- **Target Category:** `benchmark`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:08:16Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 111 |
| **Symbols Indexed** | 2,237 |
| **Graph Edges** | 1,920 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,815 ms (1.81 s) |
| **Total Findings** | **220** |
| **Confirmed / Heuristic** | 135 / 85 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 132 |
| `HIGH` | 6 |
| `MEDIUM` | 82 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 82 |
| `SMG-MEM-BOUNDS` | 67 |
| `SMG-ENG-INT` | 44 |
| `SMG-ENG-DEADLOCK` | 27 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/regehr/itc-benchmarks.git /tmp/repro-BM-0422
smg scan /tmp/repro-BM-0422 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
