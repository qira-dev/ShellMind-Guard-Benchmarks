# Benchmark Report — `BM-0248` (`woodpecker-ci/woodpecker`)

- **Repository:** [woodpecker-ci/woodpecker](https://github.com/woodpecker-ci/woodpecker)
- **Pinned Commit:** [`3f041edb04d0`](https://github.com/woodpecker-ci/woodpecker/commit/3f041edb04d0bae4266a090f072aa317e918dd12)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W3`, `W3-D02-24`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:48:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 179 |
| **Symbols Indexed** | 616 |
| **Graph Edges** | 680 |
| **Entry Routes** | 7 |
| **Wall-Clock Duration** | 1,007 ms (1.01 s) |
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
| `SMG-CFG-DOCKER` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/woodpecker-ci/woodpecker.git /tmp/repro-BM-0248
smg scan /tmp/repro-BM-0248 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
