# Benchmark Report — `BM-0297` (`slsa-framework/slsa-github-generator`)

- **Repository:** [slsa-framework/slsa-github-generator](https://github.com/slsa-framework/slsa-github-generator)
- **Pinned Commit:** [`0e6b7f6378de`](https://github.com/slsa-framework/slsa-github-generator/commit/0e6b7f6378de8afbc8b31f7f6f820efc6d186552)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W5`, `W5-D02-19`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:52:41Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 31 |
| **Symbols Indexed** | 93 |
| **Graph Edges** | 90 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 257 ms (0.26 s) |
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
git clone --depth 1 https://github.com/slsa-framework/slsa-github-generator.git /tmp/repro-BM-0297
smg scan /tmp/repro-BM-0297 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
