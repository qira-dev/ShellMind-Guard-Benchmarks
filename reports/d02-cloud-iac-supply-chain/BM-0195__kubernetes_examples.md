# Benchmark Report — `BM-0195` (`kubernetes/examples`)

- **Repository:** [kubernetes/examples](https://github.com/kubernetes/examples)
- **Pinned Commit:** [`22934a040acb`](https://github.com/kubernetes/examples/commit/22934a040acbb0c0aa103023ccbd871507bf17f6)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W1`, `D02-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:39:02Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 341 |
| **Symbols Indexed** | 81 |
| **Graph Edges** | 24 |
| **Entry Routes** | 7 |
| **Wall-Clock Duration** | 345 ms (0.34 s) |
| **Total Findings** | **43** |
| **Confirmed / Heuristic** | 42 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 16 |
| `HIGH` | 14 |
| `MEDIUM` | 13 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-K8S-001` | 23 |
| `SMG-CFG-DOCKER` | 16 |
| `SMG-CICD-001` | 1 |
| `SMG-K8S-002` | 1 |
| `SMG-SSRF-001` | 1 |
| `SMG-XSS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/kubernetes/examples.git /tmp/repro-BM-0195
smg scan /tmp/repro-BM-0195 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
