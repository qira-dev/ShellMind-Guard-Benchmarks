# Benchmark Report — `BM-0198` (`prometheus-community/helm-charts`)

- **Repository:** [prometheus-community/helm-charts](https://github.com/prometheus-community/helm-charts)
- **Pinned Commit:** [`9c12a745047c`](https://github.com/prometheus-community/helm-charts/commit/9c12a745047c642429ddb75fe19be2886ad28c5b)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W1`, `D02-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:39:44Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 308 |
| **Symbols Indexed** | 45 |
| **Graph Edges** | 39 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,129 ms (1.13 s) |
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
git clone --depth 1 https://github.com/prometheus-community/helm-charts.git /tmp/repro-BM-0198
smg scan /tmp/repro-BM-0198 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
