# Benchmark Report — `BM-0184` (`micronaut-projects/micronaut-core`)

- **Repository:** [micronaut-projects/micronaut-core](https://github.com/micronaut-projects/micronaut-core)
- **Pinned Commit:** [`280015707d7f`](https://github.com/micronaut-projects/micronaut-core/commit/280015707d7f6fe84888408ed9450dc53ebab5bf)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-43`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:30:46Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 174 |
| **Symbols Indexed** | 1,294 |
| **Graph Edges** | 2,675 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,442 ms (3.44 s) |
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
git clone --depth 1 https://github.com/micronaut-projects/micronaut-core.git /tmp/repro-BM-0184
smg scan /tmp/repro-BM-0184 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
