# Benchmark Report — `BM-0201` (`github/codeql-action`)

- **Repository:** [github/codeql-action](https://github.com/github/codeql-action)
- **Pinned Commit:** [`7bac640ac6f6`](https://github.com/github/codeql-action/commit/7bac640ac6f64ac363059485c29a32930e1abf66)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W1`, `D02-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:40:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 359 |
| **Symbols Indexed** | 922 |
| **Graph Edges** | 1,891 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,308 ms (2.31 s) |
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
| `SMG-ZIP-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/github/codeql-action.git /tmp/repro-BM-0201
smg scan /tmp/repro-BM-0201 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
