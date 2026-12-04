# Benchmark Report — `BM-0213` (`pulumi/pulumi`)

- **Repository:** [pulumi/pulumi](https://github.com/pulumi/pulumi)
- **Pinned Commit:** [`23bdb4301d02`](https://github.com/pulumi/pulumi/commit/23bdb4301d02a62be5fa4cf2dcea2d86776c012e)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:41:43Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 45 |
| **Symbols Indexed** | 463 |
| **Graph Edges** | 878 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 2,087 ms (2.09 s) |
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
git clone --depth 1 https://github.com/pulumi/pulumi.git /tmp/repro-BM-0213
smg scan /tmp/repro-BM-0213 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
