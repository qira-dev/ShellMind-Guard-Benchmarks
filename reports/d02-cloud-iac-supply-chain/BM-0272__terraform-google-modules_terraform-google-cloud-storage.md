# Benchmark Report — `BM-0272` (`terraform-google-modules/terraform-google-cloud-storage`)

- **Repository:** [terraform-google-modules/terraform-google-cloud-storage](https://github.com/terraform-google-modules/terraform-google-cloud-storage)
- **Pinned Commit:** [`c7effc0be0f4`](https://github.com/terraform-google-modules/terraform-google-cloud-storage/commit/c7effc0be0f4de78ae45d8d9d426f8478cc397ca)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-24`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:50:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 33 |
| **Symbols Indexed** | 21 |
| **Graph Edges** | 12 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 253 ms (0.25 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-IAC-PUBLIC` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/terraform-google-modules/terraform-google-cloud-storage.git /tmp/repro-BM-0272
smg scan /tmp/repro-BM-0272 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
