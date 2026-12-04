# Benchmark Report — `BM-0227` (`hashicorp/packer`)

- **Repository:** [hashicorp/packer](https://github.com/hashicorp/packer)
- **Pinned Commit:** [`a6b45ea98389`](https://github.com/hashicorp/packer/commit/a6b45ea98389ea2b8affcc35d0544d5656ed7dfb)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:44:36Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 186 |
| **Symbols Indexed** | 236 |
| **Graph Edges** | 468 |
| **Entry Routes** | 8 |
| **Wall-Clock Duration** | 830 ms (0.83 s) |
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
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/hashicorp/packer.git /tmp/repro-BM-0227
smg scan /tmp/repro-BM-0227 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
