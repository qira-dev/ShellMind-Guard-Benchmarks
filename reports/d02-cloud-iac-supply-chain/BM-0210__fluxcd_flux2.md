# Benchmark Report — `BM-0210` (`fluxcd/flux2`)

- **Repository:** [fluxcd/flux2](https://github.com/fluxcd/flux2)
- **Pinned Commit:** [`bbaaff69c53a`](https://github.com/fluxcd/flux2/commit/bbaaff69c53a0c3422eef80a7612e8e9486ba3df)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:41:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 378 |
| **Symbols Indexed** | 1,181 |
| **Graph Edges** | 3,025 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,701 ms (1.70 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 6 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 0 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-K8S-002` | 6 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/fluxcd/flux2.git /tmp/repro-BM-0210
smg scan /tmp/repro-BM-0210 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
