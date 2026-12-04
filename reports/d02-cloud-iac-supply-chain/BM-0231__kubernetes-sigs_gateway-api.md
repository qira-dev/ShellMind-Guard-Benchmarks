# Benchmark Report — `BM-0231` (`kubernetes-sigs/gateway-api`)

- **Repository:** [kubernetes-sigs/gateway-api](https://github.com/kubernetes-sigs/gateway-api)
- **Pinned Commit:** [`6728ab437d9c`](https://github.com/kubernetes-sigs/gateway-api/commit/6728ab437d9c87109aa5a4153fc15ea2a1a0ab10)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:44:53Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 335 |
| **Symbols Indexed** | 1,855 |
| **Graph Edges** | 2,761 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 5,587 ms (5.59 s) |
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
git clone --depth 1 https://github.com/kubernetes-sigs/gateway-api.git /tmp/repro-BM-0231
smg scan /tmp/repro-BM-0231 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
