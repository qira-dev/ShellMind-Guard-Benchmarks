# Benchmark Report — `BM-0234` (`rancher/rancher`)

- **Repository:** [rancher/rancher](https://github.com/rancher/rancher)
- **Pinned Commit:** [`168cdb157671`](https://github.com/rancher/rancher/commit/168cdb15767185bd6be8d98a03261c632b4a4543)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:45:18Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 451 |
| **Symbols Indexed** | 3,156 |
| **Graph Edges** | 4,272 |
| **Entry Routes** | 142 |
| **Wall-Clock Duration** | 4,862 ms (4.86 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 2 / 2 |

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
| `SMG-CFG-JWT-LOGIC` | 2 |
| `SMG-AUTH-PKCE` | 1 |
| `SMG-CSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/rancher/rancher.git /tmp/repro-BM-0234
smg scan /tmp/repro-BM-0234 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
