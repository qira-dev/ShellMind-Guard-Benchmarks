# Benchmark Report — `BM-0300` (`terraform-aws-modules/terraform-aws-autoscaling`)

- **Repository:** [terraform-aws-modules/terraform-aws-autoscaling](https://github.com/terraform-aws-modules/terraform-aws-autoscaling)
- **Pinned Commit:** [`6d1bd51670bb`](https://github.com/terraform-aws-modules/terraform-aws-autoscaling/commit/6d1bd51670bbc10310a33273aee1fe329da0645b)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-22`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:53:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 20 |
| **Symbols Indexed** | 34 |
| **Graph Edges** | 9 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 296 ms (0.30 s) |
| **Total Findings** | **10** |
| **Confirmed / Heuristic** | 3 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 7 |
| `SMG-CFG-IAC-CRYPTO` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/terraform-aws-modules/terraform-aws-autoscaling.git /tmp/repro-BM-0300
smg scan /tmp/repro-BM-0300 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
