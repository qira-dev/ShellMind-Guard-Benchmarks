# Benchmark Report — `BM-0244` (`Azure/terraform-azurerm-network`)

- **Repository:** [Azure/terraform-azurerm-network](https://github.com/Azure/terraform-azurerm-network)
- **Pinned Commit:** [`e254dac4519f`](https://github.com/Azure/terraform-azurerm-network/commit/e254dac4519f2b847becfa9b738e371e2517aeb5)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-20`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:46:22Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 20 |
| **Symbols Indexed** | 7 |
| **Graph Edges** | 2 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 241 ms (0.24 s) |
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
git clone --depth 1 https://github.com/Azure/terraform-azurerm-network.git /tmp/repro-BM-0244
smg scan /tmp/repro-BM-0244 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
