# Benchmark Report — `BM-0181` (`jhipster/generator-jhipster`)

- **Repository:** [jhipster/generator-jhipster](https://github.com/jhipster/generator-jhipster)
- **Pinned Commit:** [`608d82464833`](https://github.com/jhipster/generator-jhipster/commit/608d82464833baecc130210ac61ba463957f6d7e)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-40`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:30:32Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 94 ms (0.09 s) |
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
| `SMG-CFG-DOCKER` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/jhipster/generator-jhipster.git /tmp/repro-BM-0181
smg scan /tmp/repro-BM-0181 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
