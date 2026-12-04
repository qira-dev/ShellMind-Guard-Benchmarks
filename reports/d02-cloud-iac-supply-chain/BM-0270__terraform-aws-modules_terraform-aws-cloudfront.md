# Benchmark Report — `BM-0270` (`terraform-aws-modules/terraform-aws-cloudfront`)

- **Repository:** [terraform-aws-modules/terraform-aws-cloudfront](https://github.com/terraform-aws-modules/terraform-aws-cloudfront)
- **Pinned Commit:** [`08d61f52ba35`](https://github.com/terraform-aws-modules/terraform-aws-cloudfront/commit/08d61f52ba35837e42f8e4d7e2333c5bca859f9e)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-22`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:50:22Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 38 |
| **Symbols Indexed** | 55 |
| **Graph Edges** | 8 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 261 ms (0.26 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 0 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 7 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/terraform-aws-modules/terraform-aws-cloudfront.git /tmp/repro-BM-0270
smg scan /tmp/repro-BM-0270 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
