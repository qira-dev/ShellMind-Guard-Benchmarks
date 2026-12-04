# Benchmark Report — `BM-0030` (`fastify/fastify`)

- **Repository:** [fastify/fastify](https://github.com/fastify/fastify)
- **Pinned Commit:** [`34402707b774`](https://github.com/fastify/fastify/commit/34402707b7743e11e58de0c05f03b455ae7cee41)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:02:22Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 139 |
| **Symbols Indexed** | 580 |
| **Graph Edges** | 350 |
| **Entry Routes** | 113 |
| **Wall-Clock Duration** | 1,456 ms (1.46 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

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
| `SMG-CICD-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/fastify/fastify.git /tmp/repro-BM-0030
smg scan /tmp/repro-BM-0030 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
