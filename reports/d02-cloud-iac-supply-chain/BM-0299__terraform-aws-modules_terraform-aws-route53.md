# Benchmark Report — `BM-0299` (`terraform-aws-modules/terraform-aws-route53`)

- **Repository:** [terraform-aws-modules/terraform-aws-route53](https://github.com/terraform-aws-modules/terraform-aws-route53)
- **Pinned Commit:** [`883f987d6bb3`](https://github.com/terraform-aws-modules/terraform-aws-route53/commit/883f987d6bb328c09bd4dfc5a04024534b371d59)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-21`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:53:29Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 48 |
| **Symbols Indexed** | 44 |
| **Graph Edges** | 26 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 249 ms (0.25 s) |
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
git clone --depth 1 https://github.com/terraform-aws-modules/terraform-aws-route53.git /tmp/repro-BM-0299
smg scan /tmp/repro-BM-0299 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
