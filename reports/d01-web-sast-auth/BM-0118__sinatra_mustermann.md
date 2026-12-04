# Benchmark Report — `BM-0118` (`sinatra/mustermann`)

- **Repository:** [sinatra/mustermann](https://github.com/sinatra/mustermann)
- **Pinned Commit:** [`7e7440f19c1b`](https://github.com/sinatra/mustermann/commit/7e7440f19c1b8d97da4cc0608ef885f22961edc6)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-22`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:16:02Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 41 |
| **Symbols Indexed** | 341 |
| **Graph Edges** | 467 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 432 ms (0.43 s) |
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
git clone --depth 1 https://github.com/sinatra/mustermann.git /tmp/repro-BM-0118
smg scan /tmp/repro-BM-0118 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
