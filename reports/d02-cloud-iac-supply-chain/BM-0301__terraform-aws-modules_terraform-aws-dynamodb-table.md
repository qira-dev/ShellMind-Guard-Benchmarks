# Benchmark Report — `BM-0301` (`terraform-aws-modules/terraform-aws-dynamodb-table`)

- **Repository:** [terraform-aws-modules/terraform-aws-dynamodb-table](https://github.com/terraform-aws-modules/terraform-aws-dynamodb-table)
- **Pinned Commit:** [`0be573f36fa4`](https://github.com/terraform-aws-modules/terraform-aws-dynamodb-table/commit/0be573f36fa436cc2953a2615eba89239c033e6c)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-23`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:53:31Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 34 |
| **Symbols Indexed** | 29 |
| **Graph Edges** | 15 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 200 ms (0.20 s) |
| **Total Findings** | **12** |
| **Confirmed / Heuristic** | 5 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 12 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 7 |
| `SMG-CFG-IAC-CRYPTO` | 5 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/terraform-aws-modules/terraform-aws-dynamodb-table.git /tmp/repro-BM-0301
smg scan /tmp/repro-BM-0301 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
