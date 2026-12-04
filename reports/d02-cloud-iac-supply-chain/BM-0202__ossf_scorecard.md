# Benchmark Report — `BM-0202` (`ossf/scorecard`)

- **Repository:** [ossf/scorecard](https://github.com/ossf/scorecard)
- **Pinned Commit:** [`4c4827147222`](https://github.com/ossf/scorecard/commit/4c48271472229429091d1e65621856a377c13982)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W1`, `D02-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:40:22Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 409 |
| **Symbols Indexed** | 1,514 |
| **Graph Edges** | 2,050 |
| **Entry Routes** | 19 |
| **Wall-Clock Duration** | 2,575 ms (2.58 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 2 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 2 |
| `SMG-CFG-DOCKER` | 1 |
| `SMG-ZIP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ossf/scorecard.git /tmp/repro-BM-0202
smg scan /tmp/repro-BM-0202 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
