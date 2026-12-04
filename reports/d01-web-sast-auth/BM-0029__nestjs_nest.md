# Benchmark Report — `BM-0029` (`nestjs/nest`)

- **Repository:** [nestjs/nest](https://github.com/nestjs/nest)
- **Pinned Commit:** [`18326f418519`](https://github.com/nestjs/nest/commit/18326f418519b732805a8fbea0974fabf5189bf3)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:02:16Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 425 |
| **Symbols Indexed** | 1,510 |
| **Graph Edges** | 1,939 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,735 ms (1.74 s) |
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
git clone --depth 1 https://github.com/nestjs/nest.git /tmp/repro-BM-0029
smg scan /tmp/repro-BM-0029 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
