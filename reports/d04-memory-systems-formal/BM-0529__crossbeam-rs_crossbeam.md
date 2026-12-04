# Benchmark Report — `BM-0529` (`crossbeam-rs/crossbeam`)

- **Repository:** [crossbeam-rs/crossbeam](https://github.com/crossbeam-rs/crossbeam)
- **Pinned Commit:** [`166832b4ae90`](https://github.com/crossbeam-rs/crossbeam/commit/166832b4ae9069945cb688e620e776c1abd50e0d)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-25`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:25:34Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 27 |
| **Symbols Indexed** | 520 |
| **Graph Edges** | 555 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,420 ms (1.42 s) |
| **Total Findings** | **16** |
| **Confirmed / Heuristic** | 5 / 11 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 16 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-INT` | 9 |
| `SMG-MEM-BOUNDS` | 7 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/crossbeam-rs/crossbeam.git /tmp/repro-BM-0529
smg scan /tmp/repro-BM-0529 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
