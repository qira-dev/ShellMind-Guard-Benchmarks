# Benchmark Report — `BM-0258` (`kubernetes-sigs/metrics-server`)

- **Repository:** [kubernetes-sigs/metrics-server](https://github.com/kubernetes-sigs/metrics-server)
- **Pinned Commit:** [`994ddfe21e14`](https://github.com/kubernetes-sigs/metrics-server/commit/994ddfe21e14a17944dbe8ec1ca315798eee836d)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:49:23Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 25 |
| **Symbols Indexed** | 18 |
| **Graph Edges** | 14 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 197 ms (0.20 s) |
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
git clone --depth 1 https://github.com/kubernetes-sigs/metrics-server.git /tmp/repro-BM-0258
smg scan /tmp/repro-BM-0258 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
