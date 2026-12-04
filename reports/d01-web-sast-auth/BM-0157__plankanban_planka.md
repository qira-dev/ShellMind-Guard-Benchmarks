# Benchmark Report — `BM-0157` (`plankanban/planka`)

- **Repository:** [plankanban/planka](https://github.com/plankanban/planka)
- **Pinned Commit:** [`2cf423824a09`](https://github.com/plankanban/planka/commit/2cf423824a09f84df7dc3acf0ded9a700292d882)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:27:54Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 381 |
| **Symbols Indexed** | 664 |
| **Graph Edges** | 166 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,467 ms (2.47 s) |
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
git clone --depth 1 https://github.com/plankanban/planka.git /tmp/repro-BM-0157
smg scan /tmp/repro-BM-0157 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
