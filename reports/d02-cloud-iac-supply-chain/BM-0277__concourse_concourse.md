# Benchmark Report — `BM-0277` (`concourse/concourse`)

- **Repository:** [concourse/concourse](https://github.com/concourse/concourse)
- **Pinned Commit:** [`ef88908011d3`](https://github.com/concourse/concourse/commit/ef88908011d330ad0c0d3fa87d91473a6a172eea)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-29`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:50:52Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 180 |
| **Symbols Indexed** | 447 |
| **Graph Edges** | 529 |
| **Entry Routes** | 40 |
| **Wall-Clock Duration** | 1,933 ms (1.93 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-PATH-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/concourse/concourse.git /tmp/repro-BM-0277
smg scan /tmp/repro-BM-0277 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
