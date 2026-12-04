# Benchmark Report — `BM-0302` (`terraform-aws-modules/terraform-aws-sqs`)

- **Repository:** [terraform-aws-modules/terraform-aws-sqs](https://github.com/terraform-aws-modules/terraform-aws-sqs)
- **Pinned Commit:** [`a68b4d515f9c`](https://github.com/terraform-aws-modules/terraform-aws-sqs/commit/a68b4d515f9ccc729fb8bf84c6760c6b91302ce0)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-24`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:53:33Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 20 |
| **Symbols Indexed** | 23 |
| **Graph Edges** | 8 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 153 ms (0.15 s) |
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
git clone --depth 1 https://github.com/terraform-aws-modules/terraform-aws-sqs.git /tmp/repro-BM-0302
smg scan /tmp/repro-BM-0302 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
