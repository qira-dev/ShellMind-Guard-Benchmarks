# Benchmark Report — `BM-0090` (`forem/forem`)

- **Repository:** [forem/forem](https://github.com/forem/forem)
- **Pinned Commit:** [`5e86d3c209d9`](https://github.com/forem/forem/commit/5e86d3c209d943533be7ad03a5c057eae588e89c)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-30`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:13:11Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 683 |
| **Symbols Indexed** | 4,939 |
| **Graph Edges** | 5,371 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,956 ms (3.96 s) |
| **Total Findings** | **87** |
| **Confirmed / Heuristic** | 72 / 15 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 81 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CSRF-001` | 76 |
| `SMG-SQLI-001` | 6 |
| `SMG-SSRF-REDIRECT` | 3 |
| `SMG-SQLI-MASS` | 1 |
| `SMG-SSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/forem/forem.git /tmp/repro-BM-0090
smg scan /tmp/repro-BM-0090 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
