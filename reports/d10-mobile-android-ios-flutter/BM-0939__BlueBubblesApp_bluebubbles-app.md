# Benchmark Report — `BM-0939` (`BlueBubblesApp/bluebubbles-app`)

- **Repository:** [BlueBubblesApp/bluebubbles-app](https://github.com/BlueBubblesApp/bluebubbles-app)
- **Pinned Commit:** [`058ad9a47c0e`](https://github.com/BlueBubblesApp/bluebubbles-app/commit/058ad9a47c0e95605ecf6187fa1a1fa46ff3a3a2)
- **Domain:** `D10` — Mobile: Android, iOS & Flutter
- **Batch / Wave Origin:** `B16` (Wave `W4`, `W4-D10-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:27:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 121 |
| **Symbols Indexed** | 1,460 |
| **Graph Edges** | 2,815 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 1,556 ms (1.56 s) |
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
git clone --depth 1 https://github.com/BlueBubblesApp/bluebubbles-app.git /tmp/repro-BM-0939
smg scan /tmp/repro-BM-0939 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
