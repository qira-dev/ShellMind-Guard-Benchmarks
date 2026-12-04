# Benchmark Report — `BM-0193` (`madhuakula/kubernetes-goat`)

- **Repository:** [madhuakula/kubernetes-goat](https://github.com/madhuakula/kubernetes-goat)
- **Pinned Commit:** [`723a0db478f0`](https://github.com/madhuakula/kubernetes-goat/commit/723a0db478f050d173d23b4ce5044b65bce0bdd0)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W1`, `D02-07`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:37:57Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 86 |
| **Symbols Indexed** | 25 |
| **Graph Edges** | 2 |
| **Entry Routes** | 6 |
| **Wall-Clock Duration** | 1,744 ms (1.74 s) |
| **Total Findings** | **49** |
| **Confirmed / Heuristic** | 46 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 24 |
| `HIGH` | 9 |
| `MEDIUM` | 16 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-K8S-001` | 31 |
| `SMG-CFG-DOCKER` | 14 |
| `SMG-CFG-DEBUG` | 1 |
| `SMG-CICD-001` | 1 |
| `SMG-DEP-001` | 1 |
| `SMG-K8S-002` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/madhuakula/kubernetes-goat.git /tmp/repro-BM-0193
smg scan /tmp/repro-BM-0193 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
