# Benchmark Report — `BM-0116` (`redmine/redmine`)

- **Repository:** [redmine/redmine](https://github.com/redmine/redmine)
- **Pinned Commit:** [`59a66ef0e9da`](https://github.com/redmine/redmine/commit/59a66ef0e9da8703a222157b6ebac6bfb44c48a0)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-20`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:15:53Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 187 |
| **Symbols Indexed** | 1,704 |
| **Graph Edges** | 2,503 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,459 ms (2.46 s) |
| **Total Findings** | **21** |
| **Confirmed / Heuristic** | 14 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 20 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CSRF-001` | 9 |
| `SMG-DOS-001` | 4 |
| `SMG-CFG-TLS` | 2 |
| `SMG-CRYPTO-001` | 2 |
| `SMG-SSRF-REDIRECT` | 2 |
| `SMG-SQLI-001` | 1 |
| `SMG-XSS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/redmine/redmine.git /tmp/repro-BM-0116
smg scan /tmp/repro-BM-0116 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
