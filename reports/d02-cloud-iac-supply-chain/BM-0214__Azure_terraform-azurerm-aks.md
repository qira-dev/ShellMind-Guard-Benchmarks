# Benchmark Report — `BM-0214` (`Azure/terraform-azurerm-aks`)

- **Repository:** [Azure/terraform-azurerm-aks](https://github.com/Azure/terraform-azurerm-aks)
- **Pinned Commit:** [`58ffc7c71a36`](https://github.com/Azure/terraform-azurerm-aks/commit/58ffc7c71a36871dc955ded13816fd29ac798791)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:41:55Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 66 |
| **Symbols Indexed** | 137 |
| **Graph Edges** | 68 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,693 ms (4.69 s) |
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
| `SMG-CFG-IAC-IAM` | 1 |
| `SMG-CFG-IAC-NET` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Azure/terraform-azurerm-aks.git /tmp/repro-BM-0214
smg scan /tmp/repro-BM-0214 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
