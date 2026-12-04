# Benchmark Report — `BM-0235` (`k3s-io/k3s`)

- **Repository:** [k3s-io/k3s](https://github.com/k3s-io/k3s)
- **Pinned Commit:** [`85fd92559c6d`](https://github.com/k3s-io/k3s/commit/85fd92559c6de1717820da2401e64131f3d6b188)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:45:27Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 57 |
| **Symbols Indexed** | 314 |
| **Graph Edges** | 378 |
| **Entry Routes** | 11 |
| **Wall-Clock Duration** | 635 ms (0.64 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/k3s-io/k3s.git /tmp/repro-BM-0235
smg scan /tmp/repro-BM-0235 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
