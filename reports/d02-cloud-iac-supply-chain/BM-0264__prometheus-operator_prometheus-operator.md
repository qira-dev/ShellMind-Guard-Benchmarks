# Benchmark Report — `BM-0264` (`prometheus-operator/prometheus-operator`)

- **Repository:** [prometheus-operator/prometheus-operator](https://github.com/prometheus-operator/prometheus-operator)
- **Pinned Commit:** [`905940b5444b`](https://github.com/prometheus-operator/prometheus-operator/commit/905940b5444b073782be88f726ef3d73f1a754fa)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:50:02Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 118 |
| **Symbols Indexed** | 310 |
| **Graph Edges** | 646 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,964 ms (1.96 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 0 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 2 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-DOS-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/prometheus-operator/prometheus-operator.git /tmp/repro-BM-0264
smg scan /tmp/repro-BM-0264 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
