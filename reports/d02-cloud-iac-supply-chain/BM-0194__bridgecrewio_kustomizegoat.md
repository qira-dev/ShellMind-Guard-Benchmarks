# Benchmark Report — `BM-0194` (`bridgecrewio/kustomizegoat`)

- **Repository:** [bridgecrewio/kustomizegoat](https://github.com/bridgecrewio/kustomizegoat)
- **Pinned Commit:** [`ef912fdcddb1`](https://github.com/bridgecrewio/kustomizegoat/commit/ef912fdcddb182f292191552fb70f85b07422467)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W1`, `D02-08`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:39:00Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 12 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 170 ms (0.17 s) |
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
git clone --depth 1 https://github.com/bridgecrewio/kustomizegoat.git /tmp/repro-BM-0194
smg scan /tmp/repro-BM-0194 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
