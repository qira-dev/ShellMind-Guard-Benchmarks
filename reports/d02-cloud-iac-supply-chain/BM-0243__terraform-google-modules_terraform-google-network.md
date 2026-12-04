# Benchmark Report — `BM-0243` (`terraform-google-modules/terraform-google-network`)

- **Repository:** [terraform-google-modules/terraform-google-network](https://github.com/terraform-google-modules/terraform-google-network)
- **Pinned Commit:** [`91352bed3014`](https://github.com/terraform-google-modules/terraform-google-network/commit/91352bed3014ddbfb323d979b6413a90e7253acf)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-19`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:46:19Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 306 |
| **Symbols Indexed** | 255 |
| **Graph Edges** | 95 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 780 ms (0.78 s) |
| **Total Findings** | **12** |
| **Confirmed / Heuristic** | 12 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 0 |
| `MEDIUM` | 10 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-IAC-NET` | 12 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/terraform-google-modules/terraform-google-network.git /tmp/repro-BM-0243
smg scan /tmp/repro-BM-0243 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
