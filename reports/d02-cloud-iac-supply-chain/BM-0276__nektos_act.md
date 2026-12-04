# Benchmark Report — `BM-0276` (`nektos/act`)

- **Repository:** [nektos/act](https://github.com/nektos/act)
- **Pinned Commit:** [`9ae6f10002ba`](https://github.com/nektos/act/commit/9ae6f10002ba61c3af7112d2a2df1458e22d872a)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-28`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:50:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 22 |
| **Symbols Indexed** | 495 |
| **Graph Edges** | 1,139 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,363 ms (1.36 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-TLS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/nektos/act.git /tmp/repro-BM-0276
smg scan /tmp/repro-BM-0276 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
