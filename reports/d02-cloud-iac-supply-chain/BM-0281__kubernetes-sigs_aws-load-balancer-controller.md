# Benchmark Report — `BM-0281` (`kubernetes-sigs/aws-load-balancer-controller`)

- **Repository:** [kubernetes-sigs/aws-load-balancer-controller](https://github.com/kubernetes-sigs/aws-load-balancer-controller)
- **Pinned Commit:** [`2cd446316bf2`](https://github.com/kubernetes-sigs/aws-load-balancer-controller/commit/2cd446316bf226ae83958b3bcab9426ab07947a5)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:51:23Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 67 |
| **Symbols Indexed** | 372 |
| **Graph Edges** | 326 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 465 ms (0.47 s) |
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
git clone --depth 1 https://github.com/kubernetes-sigs/aws-load-balancer-controller.git /tmp/repro-BM-0281
smg scan /tmp/repro-BM-0281 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
