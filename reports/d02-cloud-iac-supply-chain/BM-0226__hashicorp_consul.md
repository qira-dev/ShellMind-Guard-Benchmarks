# Benchmark Report — `BM-0226` (`hashicorp/consul`)

- **Repository:** [hashicorp/consul](https://github.com/hashicorp/consul)
- **Pinned Commit:** [`813225200112`](https://github.com/hashicorp/consul/commit/8132252001122866a9fb88a79deffc183a74a71f)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:44:17Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 797 |
| **Symbols Indexed** | 7,577 |
| **Graph Edges** | 17,468 |
| **Entry Routes** | 108 |
| **Wall-Clock Duration** | 11,632 ms (11.63 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 4 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 4 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-API-001` | 2 |
| `SMG-CFG-CRYPTO` | 2 |
| `SMG-CRYPTO-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/hashicorp/consul.git /tmp/repro-BM-0226
smg scan /tmp/repro-BM-0226 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
