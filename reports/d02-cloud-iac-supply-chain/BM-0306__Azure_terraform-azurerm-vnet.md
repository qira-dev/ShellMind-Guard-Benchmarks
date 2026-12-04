# Benchmark Report — `BM-0306` (`Azure/terraform-azurerm-vnet`)

- **Repository:** [Azure/terraform-azurerm-vnet](https://github.com/Azure/terraform-azurerm-vnet)
- **Pinned Commit:** [`042b225e3d7e`](https://github.com/Azure/terraform-azurerm-vnet/commit/042b225e3d7e2e26cea6633eeacc6b022420815e)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-28`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:53:39Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 42 |
| **Symbols Indexed** | 34 |
| **Graph Edges** | 11 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 151 ms (0.15 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Azure/terraform-azurerm-vnet.git /tmp/repro-BM-0306
smg scan /tmp/repro-BM-0306 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
