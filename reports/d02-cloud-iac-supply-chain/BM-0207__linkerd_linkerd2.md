# Benchmark Report — `BM-0207` (`linkerd/linkerd2`)

- **Repository:** [linkerd/linkerd2](https://github.com/linkerd/linkerd2)
- **Pinned Commit:** [`65d412d0f52e`](https://github.com/linkerd/linkerd2/commit/65d412d0f52e816b26db9a145db7c86c96652f81)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:41:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 387 |
| **Symbols Indexed** | 1,051 |
| **Graph Edges** | 1,652 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,985 ms (1.99 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 1 |
| `SMG-K8S-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/linkerd/linkerd2.git /tmp/repro-BM-0207
smg scan /tmp/repro-BM-0207 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
