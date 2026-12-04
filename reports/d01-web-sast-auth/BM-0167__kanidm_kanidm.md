# Benchmark Report — `BM-0167` (`kanidm/kanidm`)

- **Repository:** [kanidm/kanidm](https://github.com/kanidm/kanidm)
- **Pinned Commit:** [`faa26da61d07`](https://github.com/kanidm/kanidm/commit/faa26da61d07937c871a35d604dc838dc3d37b39)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-26`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:28:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 83 |
| **Symbols Indexed** | 1,154 |
| **Graph Edges** | 854 |
| **Entry Routes** | 187 |
| **Wall-Clock Duration** | 3,849 ms (3.85 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/kanidm/kanidm.git /tmp/repro-BM-0167
smg scan /tmp/repro-BM-0167 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
