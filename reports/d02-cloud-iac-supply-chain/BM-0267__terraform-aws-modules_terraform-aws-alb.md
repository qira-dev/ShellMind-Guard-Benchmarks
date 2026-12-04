# Benchmark Report — `BM-0267` (`terraform-aws-modules/terraform-aws-alb`)

- **Repository:** [terraform-aws-modules/terraform-aws-alb](https://github.com/terraform-aws-modules/terraform-aws-alb)
- **Pinned Commit:** [`6c6e48c10d45`](https://github.com/terraform-aws-modules/terraform-aws-alb/commit/6c6e48c10d450d01cf6715346e926df0b858efc2)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-19`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:50:17Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 38 |
| **Symbols Indexed** | 63 |
| **Graph Edges** | 19 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 264 ms (0.26 s) |
| **Total Findings** | **11** |
| **Confirmed / Heuristic** | 4 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 4 |
| `MEDIUM` | 7 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 7 |
| `SMG-CFG-IAC-NET` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/terraform-aws-modules/terraform-aws-alb.git /tmp/repro-BM-0267
smg scan /tmp/repro-BM-0267 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
