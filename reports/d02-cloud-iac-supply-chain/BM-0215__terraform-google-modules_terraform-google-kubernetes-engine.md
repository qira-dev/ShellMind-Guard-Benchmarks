# Benchmark Report — `BM-0215` (`terraform-google-modules/terraform-google-kubernetes-engine`)

- **Repository:** [terraform-google-modules/terraform-google-kubernetes-engine](https://github.com/terraform-google-modules/terraform-google-kubernetes-engine)
- **Pinned Commit:** [`5b11fc68e2c1`](https://github.com/terraform-google-modules/terraform-google-kubernetes-engine/commit/5b11fc68e2c1708928cd2abc05c12ba65a6c4026)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:42:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 645 |
| **Symbols Indexed** | 656 |
| **Graph Edges** | 329 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 2,690 ms (2.69 s) |
| **Total Findings** | **18** |
| **Confirmed / Heuristic** | 17 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 12 |
| `MEDIUM` | 6 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-IAC-NET` | 17 |
| `SMG-CFG-IAC-CRYPTO` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/terraform-google-modules/terraform-google-kubernetes-engine.git /tmp/repro-BM-0215
smg scan /tmp/repro-BM-0215 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
