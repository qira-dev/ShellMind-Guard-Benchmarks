# Benchmark Report — `BM-0117` (`activeadmin/activeadmin`)

- **Repository:** [activeadmin/activeadmin](https://github.com/activeadmin/activeadmin)
- **Pinned Commit:** [`40731073f3b5`](https://github.com/activeadmin/activeadmin/commit/40731073f3b5fada25760c92ccfedd57da9652a9)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-21`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:15:58Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 97 |
| **Symbols Indexed** | 593 |
| **Graph Edges** | 314 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 298 ms (0.30 s) |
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
git clone --depth 1 https://github.com/activeadmin/activeadmin.git /tmp/repro-BM-0117
smg scan /tmp/repro-BM-0117 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
