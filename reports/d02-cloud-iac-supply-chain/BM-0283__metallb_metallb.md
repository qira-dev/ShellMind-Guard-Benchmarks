# Benchmark Report — `BM-0283` (`metallb/metallb`)

- **Repository:** [metallb/metallb](https://github.com/metallb/metallb)
- **Pinned Commit:** [`44aa48a16282`](https://github.com/metallb/metallb/commit/44aa48a1628289a7715f7bfe7a4d13b4a2bf4c13)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:51:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 19 |
| **Symbols Indexed** | 12 |
| **Graph Edges** | 13 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 208 ms (0.21 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 5 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 2 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-K8S-001` | 4 |
| `SMG-CFG-DOCKER` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/metallb/metallb.git /tmp/repro-BM-0283
smg scan /tmp/repro-BM-0283 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
