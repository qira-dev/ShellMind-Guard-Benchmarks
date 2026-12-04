# Benchmark Report — `BM-0197` (`cert-manager/cert-manager`)

- **Repository:** [cert-manager/cert-manager](https://github.com/cert-manager/cert-manager)
- **Pinned Commit:** [`bb0b2ef319cd`](https://github.com/cert-manager/cert-manager/commit/bb0b2ef319cdbe5f38b0dc67727cd71a48ebb9d5)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W1`, `D02-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:39:33Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 868 |
| **Symbols Indexed** | 4,101 |
| **Graph Edges** | 5,126 |
| **Entry Routes** | 16 |
| **Wall-Clock Duration** | 6,720 ms (6.72 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 4 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-TLS` | 1 |
| `SMG-CMDI-001` | 1 |
| `SMG-PATH-001` | 1 |
| `SMG-SEC-KEY` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/cert-manager/cert-manager.git /tmp/repro-BM-0197
smg scan /tmp/repro-BM-0197 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
