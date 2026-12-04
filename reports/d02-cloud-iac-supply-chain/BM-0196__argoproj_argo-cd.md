# Benchmark Report — `BM-0196` (`argoproj/argo-cd`)

- **Repository:** [argoproj/argo-cd](https://github.com/argoproj/argo-cd)
- **Pinned Commit:** [`a29acc9f99a6`](https://github.com/argoproj/argo-cd/commit/a29acc9f99a6ff8247377d14fd1eaa9e4352ee35)
- **Domain:** `D02` — Cloud, IaC, K8s, CI/CD & Supply Chain
- **Batch / Wave Origin:** `B04` (Wave `W1`, `D02-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:39:03Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,605 |
| **Symbols Indexed** | 6,798 |
| **Graph Edges** | 10,353 |
| **Entry Routes** | 104 |
| **Wall-Clock Duration** | 14,404 ms (14.40 s) |
| **Total Findings** | **45** |
| **Confirmed / Heuristic** | 32 / 13 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 16 |
| `HIGH` | 13 |
| `MEDIUM` | 7 |
| `LOW` | 9 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-JWT-LOGIC` | 10 |
| `SMG-CFG-DOCKER` | 6 |
| `SMG-DOS-001` | 6 |
| `SMG-K8S-002` | 5 |
| `SMG-CFG-TLS` | 4 |
| `SMG-FE-ERR` | 3 |
| `SMG-FE-TABNAB` | 3 |
| `SMG-CRYPTO-001` | 2 |
| `SMG-SSRF-001` | 2 |
| `SMG-CFG-CORS` | 1 |
| `SMG-CICD-001` | 1 |
| `SMG-DEP-001` | 1 |
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/argoproj/argo-cd.git /tmp/repro-BM-0196
smg scan /tmp/repro-BM-0196 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
