# Benchmark Report — `BM-0177` (`apache/superset`)

- **Repository:** [apache/superset](https://github.com/apache/superset)
- **Pinned Commit:** [`b2462c063fb1`](https://github.com/apache/superset/commit/b2462c063fb16969c13d6d07a6faad865973bd31)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-36`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:30:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 65 |
| **Symbols Indexed** | 582 |
| **Graph Edges** | 620 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 2,645 ms (2.65 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SSRF-REDIRECT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/apache/superset.git /tmp/repro-BM-0177
smg scan /tmp/repro-BM-0177 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
