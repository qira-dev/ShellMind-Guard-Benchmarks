# Benchmark Report — `BM-0265` (`grafana/loki`)

- **Repository:** [grafana/loki](https://github.com/grafana/loki)
- **Pinned Commit:** [`81613ab206f5`](https://github.com/grafana/loki/commit/81613ab206f5795260839bc5197a13e3457b50fc)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:50:08Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 204 |
| **Symbols Indexed** | 178 |
| **Graph Edges** | 183 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 1,212 ms (1.21 s) |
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
git clone --depth 1 https://github.com/grafana/loki.git /tmp/repro-BM-0265
smg scan /tmp/repro-BM-0265 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
