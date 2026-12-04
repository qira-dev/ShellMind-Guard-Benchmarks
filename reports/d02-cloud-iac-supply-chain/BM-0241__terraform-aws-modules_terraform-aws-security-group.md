# Benchmark Report — `BM-0241` (`terraform-aws-modules/terraform-aws-security-group`)

- **Repository:** [terraform-aws-modules/terraform-aws-security-group](https://github.com/terraform-aws-modules/terraform-aws-security-group)
- **Pinned Commit:** [`b3c1b2e8beff`](https://github.com/terraform-aws-modules/terraform-aws-security-group/commit/b3c1b2e8beff9671960f874f5569d77c803b0127)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:46:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 450 |
| **Symbols Indexed** | 127 |
| **Graph Edges** | 7 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,258 ms (1.26 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 0 / 8 |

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
| `SMG-CICD-002` | 8 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/terraform-aws-modules/terraform-aws-security-group.git /tmp/repro-BM-0241
smg scan /tmp/repro-BM-0241 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
