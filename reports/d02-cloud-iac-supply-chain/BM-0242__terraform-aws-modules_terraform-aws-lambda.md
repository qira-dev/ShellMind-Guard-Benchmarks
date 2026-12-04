# Benchmark Report — `BM-0242` (`terraform-aws-modules/terraform-aws-lambda`)

- **Repository:** [terraform-aws-modules/terraform-aws-lambda](https://github.com/terraform-aws-modules/terraform-aws-lambda)
- **Pinned Commit:** [`f40ea1242553`](https://github.com/terraform-aws-modules/terraform-aws-lambda/commit/f40ea124255388f276a561a7c6c5dbe302fda480)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:46:15Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 167 |
| **Symbols Indexed** | 313 |
| **Graph Edges** | 205 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,214 ms (1.21 s) |
| **Total Findings** | **26** |
| **Confirmed / Heuristic** | 18 / 8 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 11 |
| `MEDIUM` | 14 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-IAC-CRYPTO` | 12 |
| `SMG-CICD-002` | 7 |
| `SMG-CFG-DOCKER` | 3 |
| `SMG-CFG-CORS` | 1 |
| `SMG-CFG-IAC-LOG` | 1 |
| `SMG-CFG-IAC-PUBLIC` | 1 |
| `SMG-DEP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/terraform-aws-modules/terraform-aws-lambda.git /tmp/repro-BM-0242
smg scan /tmp/repro-BM-0242 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
