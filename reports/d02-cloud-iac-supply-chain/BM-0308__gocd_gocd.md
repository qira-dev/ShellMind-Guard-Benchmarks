# Benchmark Report — `BM-0308` (`gocd/gocd`)

- **Repository:** [gocd/gocd](https://github.com/gocd/gocd)
- **Pinned Commit:** [`5c2666f535f1`](https://github.com/gocd/gocd/commit/5c2666f535f1417510489b45918486677fd23597)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-30`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:53:44Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 7 |
| **Symbols Indexed** | 23 |
| **Graph Edges** | 13 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 145 ms (0.14 s) |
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
git clone --depth 1 https://github.com/gocd/gocd.git /tmp/repro-BM-0308
smg scan /tmp/repro-BM-0308 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
