# Benchmark Report — `BM-0290` (`dapr/dapr`)

- **Repository:** [dapr/dapr](https://github.com/dapr/dapr)
- **Pinned Commit:** [`f5429b87e0e5`](https://github.com/dapr/dapr/commit/f5429b87e0e5572727761655ccdad32819a51eb7)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:52:07Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 8 |
| **Symbols Indexed** | 83 |
| **Graph Edges** | 21 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 253 ms (0.25 s) |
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
git clone --depth 1 https://github.com/dapr/dapr.git /tmp/repro-BM-0290
smg scan /tmp/repro-BM-0290 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
