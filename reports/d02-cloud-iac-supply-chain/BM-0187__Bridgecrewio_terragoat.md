# Benchmark Report — `BM-0187` (`Bridgecrewio/terragoat`)

- **Repository:** [Bridgecrewio/terragoat](https://github.com/Bridgecrewio/terragoat)
- **Pinned Commit:** [`729f8da62c6a`](https://github.com/Bridgecrewio/terragoat/commit/729f8da62c6a85ce4af5ad3d123de97776d954c4)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W1`, `D02-01`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:37:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 62 |
| **Symbols Indexed** | 138 |
| **Graph Edges** | 122 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,170 ms (3.17 s) |
| **Total Findings** | **57** |
| **Confirmed / Heuristic** | 41 / 16 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 7 |
| `HIGH` | 38 |
| `MEDIUM` | 11 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-IAC-CRYPTO` | 29 |
| `SMG-CFG-IAC-NET` | 7 |
| `SMG-DEP-001` | 6 |
| `SMG-CFG-IAC-PUBLIC` | 4 |
| `SMG-CFG-IAC-IAM` | 3 |
| `SMG-CFG-IAC-LOG` | 3 |
| `SMG-CICD-002` | 3 |
| `SMG-CFG-DOCKER` | 1 |
| `SMG-SEC-AWS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Bridgecrewio/terragoat.git /tmp/repro-BM-0187
smg scan /tmp/repro-BM-0187 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
