# Benchmark Report — `BM-0274` (`gruntwork-io/terragrunt`)

- **Repository:** [gruntwork-io/terragrunt](https://github.com/gruntwork-io/terragrunt)
- **Pinned Commit:** [`58edb2c3fa8f`](https://github.com/gruntwork-io/terragrunt/commit/58edb2c3fa8ff46d2a03592b5e315e21b604045f)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-26`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:50:29Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 235 |
| **Symbols Indexed** | 2,116 |
| **Graph Edges** | 4,303 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 3,373 ms (3.37 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/gruntwork-io/terragrunt.git /tmp/repro-BM-0274
smg scan /tmp/repro-BM-0274 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
