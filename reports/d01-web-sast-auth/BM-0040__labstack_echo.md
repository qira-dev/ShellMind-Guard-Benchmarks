# Benchmark Report — `BM-0040` (`labstack/echo`)

- **Repository:** [labstack/echo](https://github.com/labstack/echo)
- **Pinned Commit:** [`59aacddc4a13`](https://github.com/labstack/echo/commit/59aacddc4a13904b8a80a76f1ec838c495b5feca)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:04:31Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 58 |
| **Symbols Indexed** | 584 |
| **Graph Edges** | 905 |
| **Entry Routes** | 7 |
| **Wall-Clock Duration** | 696 ms (0.70 s) |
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
git clone --depth 1 https://github.com/labstack/echo.git /tmp/repro-BM-0040
smg scan /tmp/repro-BM-0040 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
