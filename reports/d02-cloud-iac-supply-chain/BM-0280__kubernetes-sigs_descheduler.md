# Benchmark Report — `BM-0280` (`kubernetes-sigs/descheduler`)

- **Repository:** [kubernetes-sigs/descheduler](https://github.com/kubernetes-sigs/descheduler)
- **Pinned Commit:** [`7609212587c1`](https://github.com/kubernetes-sigs/descheduler/commit/7609212587c1c1d0c1f71de979ff8fbfcd896bbb)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:51:19Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 15 |
| **Symbols Indexed** | 153 |
| **Graph Edges** | 130 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 350 ms (0.35 s) |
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
git clone --depth 1 https://github.com/kubernetes-sigs/descheduler.git /tmp/repro-BM-0280
smg scan /tmp/repro-BM-0280 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
