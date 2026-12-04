# Benchmark Report — `BM-0224` (`docker/compose`)

- **Repository:** [docker/compose](https://github.com/docker/compose)
- **Pinned Commit:** [`2beea81d5c59`](https://github.com/docker/compose/commit/2beea81d5c5981b98b3643793e26d41110e4dddf)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W2`, `W2-D02-20`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:43:56Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 52 |
| **Symbols Indexed** | 559 |
| **Graph Edges** | 974 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 846 ms (0.85 s) |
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
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/docker/compose.git /tmp/repro-BM-0224
smg scan /tmp/repro-BM-0224 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
