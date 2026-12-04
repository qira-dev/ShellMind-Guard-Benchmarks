# Benchmark Report — `BM-0238` (`aquasecurity/kube-bench`)

- **Repository:** [aquasecurity/kube-bench](https://github.com/aquasecurity/kube-bench)
- **Pinned Commit:** [`acf34ecbf184`](https://github.com/aquasecurity/kube-bench/commit/acf34ecbf184fdb9e68be176d9e2e4435bb44f1e)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:46:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 309 |
| **Symbols Indexed** | 29 |
| **Graph Edges** | 20 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 702 ms (0.70 s) |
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
git clone --depth 1 https://github.com/aquasecurity/kube-bench.git /tmp/repro-BM-0238
smg scan /tmp/repro-BM-0238 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
