# Benchmark Report — `BM-0296` (`in-toto/in-toto-golang`)

- **Repository:** [in-toto/in-toto-golang](https://github.com/in-toto/in-toto-golang)
- **Pinned Commit:** [`d73848d155e6`](https://github.com/in-toto/in-toto-golang/commit/d73848d155e645fce7edc5525fd0cedd3bb77ca2)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:52:38Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 17 |
| **Symbols Indexed** | 120 |
| **Graph Edges** | 196 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 342 ms (0.34 s) |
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
git clone --depth 1 https://github.com/in-toto/in-toto-golang.git /tmp/repro-BM-0296
smg scan /tmp/repro-BM-0296 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
