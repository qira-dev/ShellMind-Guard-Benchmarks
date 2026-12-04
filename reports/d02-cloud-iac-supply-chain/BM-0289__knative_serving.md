# Benchmark Report — `BM-0289` (`knative/serving`)

- **Repository:** [knative/serving](https://github.com/knative/serving)
- **Pinned Commit:** [`418a2f78ac35`](https://github.com/knative/serving/commit/418a2f78ac352fbcbe29bee936217b9d50e0210b)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:52:02Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 139 |
| **Symbols Indexed** | 556 |
| **Graph Edges** | 700 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 1,167 ms (1.17 s) |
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
git clone --depth 1 https://github.com/knative/serving.git /tmp/repro-BM-0289
smg scan /tmp/repro-BM-0289 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
