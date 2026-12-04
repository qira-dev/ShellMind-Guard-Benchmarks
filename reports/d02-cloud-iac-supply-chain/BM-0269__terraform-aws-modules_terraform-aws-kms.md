# Benchmark Report — `BM-0269` (`terraform-aws-modules/terraform-aws-kms`)

- **Repository:** [terraform-aws-modules/terraform-aws-kms](https://github.com/terraform-aws-modules/terraform-aws-kms)
- **Pinned Commit:** [`d25e459bd43d`](https://github.com/terraform-aws-modules/terraform-aws-kms/commit/d25e459bd43d8d0bdff7c250ba6b237a12be7381)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-21`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:50:21Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 20 |
| **Symbols Indexed** | 20 |
| **Graph Edges** | 8 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 207 ms (0.21 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 1 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 8 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 7 |
| `SMG-CFG-IAC-CRYPTO` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/terraform-aws-modules/terraform-aws-kms.git /tmp/repro-BM-0269
smg scan /tmp/repro-BM-0269 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
