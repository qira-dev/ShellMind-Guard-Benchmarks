# Benchmark Report — `BM-0279` (`kubernetes-sigs/karpenter`)

- **Repository:** [kubernetes-sigs/karpenter](https://github.com/kubernetes-sigs/karpenter)
- **Pinned Commit:** [`abfd439e53f9`](https://github.com/kubernetes-sigs/karpenter/commit/abfd439e53f97dc02b893ce6a1e69de98b812c4a)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:51:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 103 |
| **Symbols Indexed** | 889 |
| **Graph Edges** | 2,647 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,244 ms (1.24 s) |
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
git clone --depth 1 https://github.com/kubernetes-sigs/karpenter.git /tmp/repro-BM-0279
smg scan /tmp/repro-BM-0279 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
