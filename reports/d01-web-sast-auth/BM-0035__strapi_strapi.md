# Benchmark Report — `BM-0035` (`strapi/strapi`)

- **Repository:** [strapi/strapi](https://github.com/strapi/strapi)
- **Pinned Commit:** [`231b98485e89`](https://github.com/strapi/strapi/commit/231b98485e890f26c2a83da8ebfb6a63bcb6c6ed)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:02:46Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 688 |
| **Symbols Indexed** | 1,801 |
| **Graph Edges** | 2,076 |
| **Entry Routes** | 10 |
| **Wall-Clock Duration** | 4,072 ms (4.07 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 1 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 2 |
| `SMG-CFG-CORS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/strapi/strapi.git /tmp/repro-BM-0035
smg scan /tmp/repro-BM-0035 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
