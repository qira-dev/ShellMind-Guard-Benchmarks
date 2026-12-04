# Benchmark Report — `BM-0108` (`koajs/koa`)

- **Repository:** [koajs/koa](https://github.com/koajs/koa)
- **Pinned Commit:** [`2862e789fc20`](https://github.com/koajs/koa/commit/2862e789fc20232aa7ee30a4c99a71862cc8f580)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:15:12Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 7 |
| **Symbols Indexed** | 105 |
| **Graph Edges** | 56 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 477 ms (0.48 s) |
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
git clone --depth 1 https://github.com/koajs/koa.git /tmp/repro-BM-0108
smg scan /tmp/repro-BM-0108 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
