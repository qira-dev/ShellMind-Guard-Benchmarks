# Benchmark Report — `BM-0007` (`expressjs/express`)

- **Repository:** [expressjs/express](https://github.com/expressjs/express)
- **Pinned Commit:** [`43fca52d28a4`](https://github.com/expressjs/express/commit/43fca52d28a422c8be48fd489cbd4f2d6152bab6)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T19:56:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 152 |
| **Symbols Indexed** | 1,385 |
| **Graph Edges** | 33 |
| **Entry Routes** | 1,229 |
| **Wall-Clock Duration** | 745 ms (0.74 s) |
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
git clone --depth 1 https://github.com/expressjs/express.git /tmp/repro-BM-0007
smg scan /tmp/repro-BM-0007 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
