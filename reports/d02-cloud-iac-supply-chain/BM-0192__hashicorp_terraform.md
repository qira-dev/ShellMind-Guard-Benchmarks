# Benchmark Report — `BM-0192` (`hashicorp/terraform`)

- **Repository:** [hashicorp/terraform](https://github.com/hashicorp/terraform)
- **Pinned Commit:** [`443ebd734f18`](https://github.com/hashicorp/terraform/commit/443ebd734f18bd3a2344e66ed6cadc5de184c6a4)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W1`, `D02-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:37:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 66 |
| **Symbols Indexed** | 364 |
| **Graph Edges** | 527 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 980 ms (0.98 s) |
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
git clone --depth 1 https://github.com/hashicorp/terraform.git /tmp/repro-BM-0192
smg scan /tmp/repro-BM-0192 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
