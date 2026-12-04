# Benchmark Report — `BM-0229` (`kubernetes-sigs/cluster-api`)

- **Repository:** [kubernetes-sigs/cluster-api](https://github.com/kubernetes-sigs/cluster-api)
- **Pinned Commit:** [`3d9788cb052a`](https://github.com/kubernetes-sigs/cluster-api/commit/3d9788cb052a2c8e2c2dd356385c302bfe988b1f)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:44:46Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 204 |
| **Symbols Indexed** | 217 |
| **Graph Edges** | 460 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 855 ms (0.85 s) |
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
git clone --depth 1 https://github.com/kubernetes-sigs/cluster-api.git /tmp/repro-BM-0229
smg scan /tmp/repro-BM-0229 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
