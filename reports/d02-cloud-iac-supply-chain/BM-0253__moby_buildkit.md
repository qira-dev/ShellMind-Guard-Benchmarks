# Benchmark Report — `BM-0253` (`moby/buildkit`)

- **Repository:** [moby/buildkit](https://github.com/moby/buildkit)
- **Pinned Commit:** [`fc4b6bb0c336`](https://github.com/moby/buildkit/commit/fc4b6bb0c336257c93f69a2bb547fd2aa1b87078)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B05` (Wave `W4`, `W4-D02-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:49:03Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 187 |
| **Symbols Indexed** | 1,257 |
| **Graph Edges** | 2,442 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 2,741 ms (2.74 s) |
| **Total Findings** | **34** |
| **Confirmed / Heuristic** | 32 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 0 |
| `MEDIUM` | 30 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-DOCKER` | 30 |
| `SMG-ENG-DEADLOCK` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/moby/buildkit.git /tmp/repro-BM-0253
smg scan /tmp/repro-BM-0253 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
