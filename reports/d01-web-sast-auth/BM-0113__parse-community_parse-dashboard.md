# Benchmark Report — `BM-0113` (`parse-community/parse-dashboard`)

- **Repository:** [parse-community/parse-dashboard](https://github.com/parse-community/parse-dashboard)
- **Pinned Commit:** [`8bc693ecb0db`](https://github.com/parse-community/parse-dashboard/commit/8bc693ecb0dbdbb3b2aff8cc5094b44f852549e1)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:15:33Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 16 |
| **Symbols Indexed** | 89 |
| **Graph Edges** | 55 |
| **Entry Routes** | 22 |
| **Wall-Clock Duration** | 949 ms (0.95 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 5 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SSRF-001` | 2 |
| `SMG-CFG-CRYPTO` | 1 |
| `SMG-FE-MSG` | 1 |
| `SMG-SSRF-REDIRECT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/parse-community/parse-dashboard.git /tmp/repro-BM-0113
smg scan /tmp/repro-BM-0113 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
