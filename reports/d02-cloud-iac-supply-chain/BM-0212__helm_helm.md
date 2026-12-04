# Benchmark Report — `BM-0212` (`helm/helm`)

- **Repository:** [helm/helm](https://github.com/helm/helm)
- **Pinned Commit:** [`cab109702873`](https://github.com/helm/helm/commit/cab109702873e8fe15bcc24f73e28915b4823d2b)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:41:39Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 64 |
| **Symbols Indexed** | 410 |
| **Graph Edges** | 550 |
| **Entry Routes** | 15 |
| **Wall-Clock Duration** | 649 ms (0.65 s) |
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
git clone --depth 1 https://github.com/helm/helm.git /tmp/repro-BM-0212
smg scan /tmp/repro-BM-0212 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
