# Benchmark Report — `BM-0217` (`terraform-aws-modules/terraform-aws-s3-bucket`)

- **Repository:** [terraform-aws-modules/terraform-aws-s3-bucket](https://github.com/terraform-aws-modules/terraform-aws-s3-bucket)
- **Pinned Commit:** [`65413ddedcd5`](https://github.com/terraform-aws-modules/terraform-aws-s3-bucket/commit/65413ddedcd584e8e7601bc72792a827ec773c23)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:42:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 113 |
| **Symbols Indexed** | 163 |
| **Graph Edges** | 57 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 716 ms (0.72 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 1 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 7 |
| `SMG-CFG-IAC-CRYPTO` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/terraform-aws-modules/terraform-aws-s3-bucket.git /tmp/repro-BM-0217
smg scan /tmp/repro-BM-0217 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
