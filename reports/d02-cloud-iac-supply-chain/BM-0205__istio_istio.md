# Benchmark Report — `BM-0205` (`istio/istio`)

- **Repository:** [istio/istio](https://github.com/istio/istio)
- **Pinned Commit:** [`c1145184094f`](https://github.com/istio/istio/commit/c1145184094ffe66a5bd84b470a0fc4a712f89ad)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:40:54Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 256 |
| **Symbols Indexed** | 269 |
| **Graph Edges** | 283 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,756 ms (1.76 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 7 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 4 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-K8S-001` | 5 |
| `SMG-CFG-DOCKER` | 1 |
| `SMG-SEC-ENV` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/istio/istio.git /tmp/repro-BM-0205
smg scan /tmp/repro-BM-0205 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
