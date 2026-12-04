# Benchmark Report — `BM-0517` (`json-c/json-c`)

- **Repository:** [json-c/json-c](https://github.com/json-c/json-c)
- **Pinned Commit:** [`114482c954c6`](https://github.com/json-c/json-c/commit/114482c954c66b7d421b9cf27684f84b72964c9a)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:24:36Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 90 |
| **Symbols Indexed** | 333 |
| **Graph Edges** | 554 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 583 ms (0.58 s) |
| **Total Findings** | **25** |
| **Confirmed / Heuristic** | 6 / 19 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 7 |
| `MEDIUM` | 15 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 12 |
| `SMG-ENG-LEAK` | 6 |
| `SMG-MEM-BOUNDS` | 4 |
| `SMG-ENG-INT` | 2 |
| `SMG-CMDI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/json-c/json-c.git /tmp/repro-BM-0517
smg scan /tmp/repro-BM-0517 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
