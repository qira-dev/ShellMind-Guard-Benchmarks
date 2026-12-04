# Benchmark Report — `BM-0303` (`terraform-aws-modules/terraform-aws-sns`)

- **Repository:** [terraform-aws-modules/terraform-aws-sns](https://github.com/terraform-aws-modules/terraform-aws-sns)
- **Pinned Commit:** [`4538b7e208f5`](https://github.com/terraform-aws-modules/terraform-aws-sns/commit/4538b7e208f5bbd6c9972f427f85c9bd735aedad)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-25`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:53:34Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 20 |
| **Symbols Indexed** | 14 |
| **Graph Edges** | 4 |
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
git clone --depth 1 https://github.com/terraform-aws-modules/terraform-aws-sns.git /tmp/repro-BM-0303
smg scan /tmp/repro-BM-0303 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
