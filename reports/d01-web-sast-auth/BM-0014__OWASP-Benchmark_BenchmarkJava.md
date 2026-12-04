# Benchmark Report — `BM-0014` (`OWASP-Benchmark/BenchmarkJava`)

- **Repository:** [OWASP-Benchmark/BenchmarkJava](https://github.com/OWASP-Benchmark/BenchmarkJava)
- **Pinned Commit:** [`cf1a3e951c25`](https://github.com/OWASP-Benchmark/BenchmarkJava/commit/cf1a3e951c25e07dee587d5d6f5474f22f81928c)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-14`)
- **Target Category:** `benchmark`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T19:59:14Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 2,820 |
| **Symbols Indexed** | 6,699 |
| **Graph Edges** | 930,136 |
| **Entry Routes** | 3 |
| **Wall-Clock Duration** | 12,893 ms (12.89 s) |
| **Total Findings** | **243** |
| **Confirmed / Heuristic** | 242 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 37 |
| `HIGH` | 204 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CRYPTO-001` | 99 |
| `SMG-XSS-001` | 74 |
| `SMG-SQLI-001` | 34 |
| `SMG-CFG-CRYPTO` | 25 |
| `SMG-CMDI-001` | 3 |
| `SMG-PATH-001` | 3 |
| `SMG-AUTH-001` | 1 |
| `SMG-CFG-DOCKER` | 1 |
| `SMG-CFG-TLS` | 1 |
| `SMG-CFG-XXE` | 1 |
| `SMG-FE-ERR` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/OWASP-Benchmark/BenchmarkJava.git /tmp/repro-BM-0014
smg scan /tmp/repro-BM-0014 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
