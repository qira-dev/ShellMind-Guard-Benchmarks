# Benchmark Report — `BM-0110` (`feathersjs/feathers`)

- **Repository:** [feathersjs/feathers](https://github.com/feathersjs/feathers)
- **Pinned Commit:** [`676a66d11495`](https://github.com/feathersjs/feathers/commit/676a66d1149594e406b699b6c0a56ddbb587791f)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:15:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 7 |
| **Symbols Indexed** | 34 |
| **Graph Edges** | 25 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 211 ms (0.21 s) |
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
git clone --depth 1 https://github.com/feathersjs/feathers.git /tmp/repro-BM-0110
smg scan /tmp/repro-BM-0110 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
