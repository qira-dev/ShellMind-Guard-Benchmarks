# Benchmark Report — `BM-0256` (`kubernetes-sigs/kustomize`)

- **Repository:** [kubernetes-sigs/kustomize](https://github.com/kubernetes-sigs/kustomize)
- **Pinned Commit:** [`046e4a161074`](https://github.com/kubernetes-sigs/kustomize/commit/046e4a1610746b2c8223985b1190463f56c9f2f7)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:49:15Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 4 |
| **Symbols Indexed** | 6 |
| **Graph Edges** | 1 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 225 ms (0.23 s) |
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
git clone --depth 1 https://github.com/kubernetes-sigs/kustomize.git /tmp/repro-BM-0256
smg scan /tmp/repro-BM-0256 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
