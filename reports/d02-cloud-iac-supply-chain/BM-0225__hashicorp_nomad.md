# Benchmark Report — `BM-0225` (`hashicorp/nomad`)

- **Repository:** [hashicorp/nomad](https://github.com/hashicorp/nomad)
- **Pinned Commit:** [`d7d6b9c28442`](https://github.com/hashicorp/nomad/commit/d7d6b9c2844222284be750cc647d8c363498c5b4)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W3`, `W3-D02-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:44:00Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 343 |
| **Symbols Indexed** | 4,471 |
| **Graph Edges** | 12,718 |
| **Entry Routes** | 314 |
| **Wall-Clock Duration** | 9,395 ms (9.39 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 1 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 2 |
| `SMG-AUTH-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/hashicorp/nomad.git /tmp/repro-BM-0225
smg scan /tmp/repro-BM-0225 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
