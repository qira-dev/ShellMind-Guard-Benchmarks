# Benchmark Report — `BM-0190` (`terraform-aws-modules/terraform-aws-eks`)

- **Repository:** [terraform-aws-modules/terraform-aws-eks](https://github.com/terraform-aws-modules/terraform-aws-eks)
- **Pinned Commit:** [`25c846a384bc`](https://github.com/terraform-aws-modules/terraform-aws-eks/commit/25c846a384bc66d16cc801d2f851431deb38de5d)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W1`, `D02-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:37:39Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 119 |
| **Symbols Indexed** | 293 |
| **Graph Edges** | 134 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 790 ms (0.79 s) |
| **Total Findings** | **15** |
| **Confirmed / Heuristic** | 4 / 11 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 8 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 7 |
| `SMG-CFG-IAC-NET` | 5 |
| `SMG-CFG-IAC-CRYPTO` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/terraform-aws-modules/terraform-aws-eks.git /tmp/repro-BM-0190
smg scan /tmp/repro-BM-0190 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
