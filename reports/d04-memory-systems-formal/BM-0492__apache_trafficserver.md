# Benchmark Report — `BM-0492` (`apache/trafficserver`)

- **Repository:** [apache/trafficserver](https://github.com/apache/trafficserver)
- **Pinned Commit:** [`1b28600a8845`](https://github.com/apache/trafficserver/commit/1b28600a8845cd8024058f9e3eead98b9bc858ae)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:21:46Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 85 |
| **Symbols Indexed** | 1,006 |
| **Graph Edges** | 1,589 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,271 ms (3.27 s) |
| **Total Findings** | **12** |
| **Confirmed / Heuristic** | 2 / 10 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 10 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 10 |
| `SMG-ENG-INT` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/apache/trafficserver.git /tmp/repro-BM-0492
smg scan /tmp/repro-BM-0492 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
