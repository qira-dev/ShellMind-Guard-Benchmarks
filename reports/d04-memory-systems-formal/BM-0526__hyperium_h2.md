# Benchmark Report — `BM-0526` (`hyperium/h2`)

- **Repository:** [hyperium/h2](https://github.com/hyperium/h2)
- **Pinned Commit:** [`025dae27c9e5`](https://github.com/hyperium/h2/commit/025dae27c9e5bb78470c646b838d99a3a299aec3)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-22`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:25:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 18 |
| **Symbols Indexed** | 443 |
| **Graph Edges** | 395 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,384 ms (2.38 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/hyperium/h2.git /tmp/repro-BM-0526
smg scan /tmp/repro-BM-0526 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
