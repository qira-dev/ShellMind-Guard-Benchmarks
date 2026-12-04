# Benchmark Report — `BM-0081` (`wagtail/wagtail`)

- **Repository:** [wagtail/wagtail](https://github.com/wagtail/wagtail)
- **Pinned Commit:** [`bf14d6cb3fec`](https://github.com/wagtail/wagtail/commit/bf14d6cb3fecb54a67d0602a8942f2e044b3c71b)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-21`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:12:06Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 207 |
| **Symbols Indexed** | 2,351 |
| **Graph Edges** | 1,294 |
| **Entry Routes** | 122 |
| **Wall-Clock Duration** | 1,819 ms (1.82 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SQLI-MASS` | 1 |
| `SMG-XSS-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/wagtail/wagtail.git /tmp/repro-BM-0081
smg scan /tmp/repro-BM-0081 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
