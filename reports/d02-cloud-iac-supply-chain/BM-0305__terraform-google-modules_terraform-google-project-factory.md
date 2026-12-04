# Benchmark Report — `BM-0305` (`terraform-google-modules/terraform-google-project-factory`)

- **Repository:** [terraform-google-modules/terraform-google-project-factory](https://github.com/terraform-google-modules/terraform-google-project-factory)
- **Pinned Commit:** [`eeda8a6ece82`](https://github.com/terraform-google-modules/terraform-google-project-factory/commit/eeda8a6ece829ceab899fbb528279bb4cff52ff7)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-27`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:53:38Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 177 |
| **Symbols Indexed** | 199 |
| **Graph Edges** | 96 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 491 ms (0.49 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 1 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-IAC-PUBLIC` | 1 |
| `SMG-DEP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/terraform-google-modules/terraform-google-project-factory.git /tmp/repro-BM-0305
smg scan /tmp/repro-BM-0305 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
