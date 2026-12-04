# Benchmark Report — `BM-0232` (`argoproj/argo-workflows`)

- **Repository:** [argoproj/argo-workflows](https://github.com/argoproj/argo-workflows)
- **Pinned Commit:** [`cc0332b89255`](https://github.com/argoproj/argo-workflows/commit/cc0332b89255c62bbfa30820d412d8794c5572bd)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:45:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 267 |
| **Symbols Indexed** | 916 |
| **Graph Edges** | 1,579 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,867 ms (1.87 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SEC-KEY` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/argoproj/argo-workflows.git /tmp/repro-BM-0232
smg scan /tmp/repro-BM-0232 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
