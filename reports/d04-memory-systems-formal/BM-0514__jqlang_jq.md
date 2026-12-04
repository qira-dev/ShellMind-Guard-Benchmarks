# Benchmark Report — `BM-0514` (`jqlang/jq`)

- **Repository:** [jqlang/jq](https://github.com/jqlang/jq)
- **Pinned Commit:** [`2b0e51cfb1cc`](https://github.com/jqlang/jq/commit/2b0e51cfb1cc8b6608c0caf4aab299944317a99f)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:24:22Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 43 |
| **Symbols Indexed** | 678 |
| **Graph Edges** | 2,357 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,097 ms (1.10 s) |
| **Total Findings** | **10** |
| **Confirmed / Heuristic** | 6 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 3 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 5 |
| `SMG-ENG-INT` | 4 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/jqlang/jq.git /tmp/repro-BM-0514
smg scan /tmp/repro-BM-0514 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
