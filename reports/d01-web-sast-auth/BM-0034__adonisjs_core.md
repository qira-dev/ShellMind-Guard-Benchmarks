# Benchmark Report — `BM-0034` (`adonisjs/core`)

- **Repository:** [adonisjs/core](https://github.com/adonisjs/core)
- **Pinned Commit:** [`75708040aeef`](https://github.com/adonisjs/core/commit/75708040aeeffe44c7d8c96c7c2abdb127970a41)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:02:44Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 150 |
| **Symbols Indexed** | 245 |
| **Graph Edges** | 121 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 706 ms (0.71 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 0 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/adonisjs/core.git /tmp/repro-BM-0034
smg scan /tmp/repro-BM-0034 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
