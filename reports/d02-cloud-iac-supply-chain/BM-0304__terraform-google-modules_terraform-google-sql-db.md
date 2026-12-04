# Benchmark Report — `BM-0304` (`terraform-google-modules/terraform-google-sql-db`)

- **Repository:** [terraform-google-modules/terraform-google-sql-db](https://github.com/terraform-google-modules/terraform-google-sql-db)
- **Pinned Commit:** [`5e5788a6e2a8`](https://github.com/terraform-google-modules/terraform-google-sql-db/commit/5e5788a6e2a85e9a7d82866e39c1e2527d909f74)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-26`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:53:36Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 139 |
| **Symbols Indexed** | 160 |
| **Graph Edges** | 88 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 536 ms (0.54 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 8 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 6 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-IAC-NET` | 4 |
| `SMG-CFG-IAC-CRYPTO` | 2 |
| `SMG-CFG-IAC-PUBLIC` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/terraform-google-modules/terraform-google-sql-db.git /tmp/repro-BM-0304
smg scan /tmp/repro-BM-0304 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
