# Benchmark Report — `BM-0123` (`sanic-org/sanic`)

- **Repository:** [sanic-org/sanic](https://github.com/sanic-org/sanic)
- **Pinned Commit:** [`5ffc7b371083`](https://github.com/sanic-org/sanic/commit/5ffc7b3710838eaf016d2f9612a86a08626915e5)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-27`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:16:26Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 135 |
| **Symbols Indexed** | 1,044 |
| **Graph Edges** | 715 |
| **Entry Routes** | 8 |
| **Wall-Clock Duration** | 1,483 ms (1.48 s) |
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
git clone --depth 1 https://github.com/sanic-org/sanic.git /tmp/repro-BM-0123
smg scan /tmp/repro-BM-0123 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
