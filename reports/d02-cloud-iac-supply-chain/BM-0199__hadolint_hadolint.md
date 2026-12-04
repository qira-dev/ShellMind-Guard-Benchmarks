# Benchmark Report — `BM-0199` (`hadolint/hadolint`)

- **Repository:** [hadolint/hadolint](https://github.com/hadolint/hadolint)
- **Pinned Commit:** [`1d901b9c0b0d`](https://github.com/hadolint/hadolint/commit/1d901b9c0b0d0445d19b1a9128d89fa55bb4604e)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W1`, `D02-13`)
- **Target Category:** `benchmark`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:39:49Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 18 |
| **Symbols Indexed** | 4 |
| **Graph Edges** | 1 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 314 ms (0.31 s) |
| **Total Findings** | **21** |
| **Confirmed / Heuristic** | 1 / 20 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 21 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 20 |
| `SMG-CFG-DOCKER` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/hadolint/hadolint.git /tmp/repro-BM-0199
smg scan /tmp/repro-BM-0199 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
