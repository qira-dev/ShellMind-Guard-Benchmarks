# Benchmark Report — `BM-0222` (`tektoncd/pipeline`)

- **Repository:** [tektoncd/pipeline](https://github.com/tektoncd/pipeline)
- **Pinned Commit:** [`dff65f9f2609`](https://github.com/tektoncd/pipeline/commit/dff65f9f2609554fed00a6ad4cbd18c197e0ca2d)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:42:56Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 140 |
| **Symbols Indexed** | 588 |
| **Graph Edges** | 830 |
| **Entry Routes** | 7 |
| **Wall-Clock Duration** | 1,932 ms (1.93 s) |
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
git clone --depth 1 https://github.com/tektoncd/pipeline.git /tmp/repro-BM-0222
smg scan /tmp/repro-BM-0222 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
