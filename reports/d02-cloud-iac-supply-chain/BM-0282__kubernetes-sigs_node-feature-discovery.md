# Benchmark Report — `BM-0282` (`kubernetes-sigs/node-feature-discovery`)

- **Repository:** [kubernetes-sigs/node-feature-discovery](https://github.com/kubernetes-sigs/node-feature-discovery)
- **Pinned Commit:** [`f70c55ae3094`](https://github.com/kubernetes-sigs/node-feature-discovery/commit/f70c55ae3094a59619978eedf51dbe50e47803c3)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:51:26Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 224 |
| **Symbols Indexed** | 107 |
| **Graph Edges** | 121 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 487 ms (0.49 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 6 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-K8S-002` | 4 |
| `SMG-K8S-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/kubernetes-sigs/node-feature-discovery.git /tmp/repro-BM-0282
smg scan /tmp/repro-BM-0282 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
