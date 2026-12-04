# Benchmark Report — `BM-0051` (`quarkusio/quarkus`)

- **Repository:** [quarkusio/quarkus](https://github.com/quarkusio/quarkus)
- **Pinned Commit:** [`ffc3bce5eb46`](https://github.com/quarkusio/quarkus/commit/ffc3bce5eb4683919236aee113e73d05661f1fbd)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-23`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:05:54Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 341 |
| **Symbols Indexed** | 1,739 |
| **Graph Edges** | 3,873 |
| **Entry Routes** | 4 |
| **Wall-Clock Duration** | 2,829 ms (2.83 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-STORAGE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/quarkusio/quarkus.git /tmp/repro-BM-0051
smg scan /tmp/repro-BM-0051 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
