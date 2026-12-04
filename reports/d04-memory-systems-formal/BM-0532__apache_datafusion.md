# Benchmark Report — `BM-0532` (`apache/datafusion`)

- **Repository:** [apache/datafusion](https://github.com/apache/datafusion)
- **Pinned Commit:** [`fc0a4edc9e13`](https://github.com/apache/datafusion/commit/fc0a4edc9e1343783c71e40f09b0fe77463db268)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-28`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:25:53Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 32 |
| **Symbols Indexed** | 746 |
| **Graph Edges** | 874 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,608 ms (1.61 s) |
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
git clone --depth 1 https://github.com/apache/datafusion.git /tmp/repro-BM-0532
smg scan /tmp/repro-BM-0532 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
