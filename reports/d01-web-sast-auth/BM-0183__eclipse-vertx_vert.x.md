# Benchmark Report — `BM-0183` (`eclipse-vertx/vert.x`)

- **Repository:** [eclipse-vertx/vert.x](https://github.com/eclipse-vertx/vert.x)
- **Pinned Commit:** [`867d40bad292`](https://github.com/eclipse-vertx/vert.x/commit/867d40bad292b806153604e67fce90a0cbb5bc63)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-42`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:30:40Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 205 |
| **Symbols Indexed** | 3,205 |
| **Graph Edges** | 5,942 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,217 ms (3.22 s) |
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
git clone --depth 1 https://github.com/eclipse-vertx/vert.x.git /tmp/repro-BM-0183
smg scan /tmp/repro-BM-0183 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
