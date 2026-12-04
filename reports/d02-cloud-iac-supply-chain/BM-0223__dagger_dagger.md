# Benchmark Report — `BM-0223` (`dagger/dagger`)

- **Repository:** [dagger/dagger](https://github.com/dagger/dagger)
- **Pinned Commit:** [`a919b7b5ac66`](https://github.com/dagger/dagger/commit/a919b7b5ac66f5f21b92689b13720d7280d009f3)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-19`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:43:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 933 |
| **Symbols Indexed** | 12,862 |
| **Graph Edges** | 53,072 |
| **Entry Routes** | 122 |
| **Wall-Clock Duration** | 26,544 ms (26.54 s) |
| **Total Findings** | **35** |
| **Confirmed / Heuristic** | 27 / 8 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 12 |
| `HIGH` | 15 |
| `MEDIUM` | 8 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 25 |
| `SMG-ENG-LEAK` | 8 |
| `SMG-CRYPTO-001` | 1 |
| `SMG-SEC-ENV` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/dagger/dagger.git /tmp/repro-BM-0223
smg scan /tmp/repro-BM-0223 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
