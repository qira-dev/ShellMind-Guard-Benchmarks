# Benchmark Report — `BM-0228` (`hashicorp/boundary`)

- **Repository:** [hashicorp/boundary](https://github.com/hashicorp/boundary)
- **Pinned Commit:** [`eeb38a1a84eb`](https://github.com/hashicorp/boundary/commit/eeb38a1a84eb17f5770ce51f77663413c9e4ecc3)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:44:40Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 144 |
| **Symbols Indexed** | 736 |
| **Graph Edges** | 1,117 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,677 ms (1.68 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/hashicorp/boundary.git /tmp/repro-BM-0228
smg scan /tmp/repro-BM-0228 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
