# Benchmark Report — `BM-0518` (`DaveGamble/cJSON`)

- **Repository:** [DaveGamble/cJSON](https://github.com/DaveGamble/cJSON)
- **Pinned Commit:** [`6d9f2443ab07`](https://github.com/DaveGamble/cJSON/commit/6d9f2443ab071f86e5d9b43025a40929ec41c46c)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:24:38Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 86 |
| **Symbols Indexed** | 577 |
| **Graph Edges** | 1,021 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 679 ms (0.68 s) |
| **Total Findings** | **11** |
| **Confirmed / Heuristic** | 6 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 4 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 9 |
| `SMG-ENG-LEAK` | 1 |
| `SMG-PATH-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/DaveGamble/cJSON.git /tmp/repro-BM-0518
smg scan /tmp/repro-BM-0518 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
