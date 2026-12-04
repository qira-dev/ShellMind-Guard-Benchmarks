# Benchmark Report — `BM-0216` (`terraform-aws-modules/terraform-aws-rds`)

- **Repository:** [terraform-aws-modules/terraform-aws-rds](https://github.com/terraform-aws-modules/terraform-aws-rds)
- **Pinned Commit:** [`175da043429c`](https://github.com/terraform-aws-modules/terraform-aws-rds/commit/175da043429cbbe41c512f976105719f6d0e538c)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:42:10Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 113 |
| **Symbols Indexed** | 99 |
| **Graph Edges** | 6 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 359 ms (0.36 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 2 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 9 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 7 |
| `SMG-CFG-IAC-CRYPTO` | 1 |
| `SMG-CFG-IAC-IAM` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/terraform-aws-modules/terraform-aws-rds.git /tmp/repro-BM-0216
smg scan /tmp/repro-BM-0216 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
