# Benchmark Report — `BM-0182` (`dropwizard/dropwizard`)

- **Repository:** [dropwizard/dropwizard](https://github.com/dropwizard/dropwizard)
- **Pinned Commit:** [`9010cab1c944`](https://github.com/dropwizard/dropwizard/commit/9010cab1c9449d43c863284ea3fbd1c6bc73515a)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-41`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:30:36Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 49 |
| **Symbols Indexed** | 269 |
| **Graph Edges** | 194 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 280 ms (0.28 s) |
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
git clone --depth 1 https://github.com/dropwizard/dropwizard.git /tmp/repro-BM-0182
smg scan /tmp/repro-BM-0182 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
