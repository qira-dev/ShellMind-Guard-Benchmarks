# Benchmark Report — `BM-0038` (`nocodb/nocodb`)

- **Repository:** [nocodb/nocodb](https://github.com/nocodb/nocodb)
- **Pinned Commit:** [`a939941981e0`](https://github.com/nocodb/nocodb/commit/a939941981e028ebaac0ae9dc50dbb822d648607)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:03:49Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,478 |
| **Symbols Indexed** | 7,514 |
| **Graph Edges** | 10,324 |
| **Entry Routes** | 351 |
| **Wall-Clock Duration** | 24,905 ms (24.91 s) |
| **Total Findings** | **72** |
| **Confirmed / Heuristic** | 26 / 46 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 5 |
| `HIGH` | 40 |
| `MEDIUM` | 16 |
| `LOW` | 11 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CSRF-001` | 25 |
| `SMG-FE-ERR` | 18 |
| `SMG-FE-TABNAB` | 9 |
| `SMG-AUTH-001` | 6 |
| `SMG-CMDI-001` | 5 |
| `SMG-CFG-PROTO` | 3 |
| `SMG-DOS-001` | 2 |
| `SMG-CFG-CORS` | 1 |
| `SMG-IDOR-001` | 1 |
| `SMG-SSRF-001` | 1 |
| `SMG-STATE-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/nocodb/nocodb.git /tmp/repro-BM-0038
smg scan /tmp/repro-BM-0038 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
