# Benchmark Report — `BM-0092` (`nopSolutions/nopCommerce`)

- **Repository:** [nopSolutions/nopCommerce](https://github.com/nopSolutions/nopCommerce)
- **Pinned Commit:** [`59c20bedbe75`](https://github.com/nopSolutions/nopCommerce/commit/59c20bedbe75e11b0091d88d6bd38205acf280fe)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-32`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:13:29Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 611 |
| **Symbols Indexed** | 2,238 |
| **Graph Edges** | 2,441 |
| **Entry Routes** | 93 |
| **Wall-Clock Duration** | 6,035 ms (6.04 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 6 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 5 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-XXE` | 5 |
| `SMG-ZIP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/nopSolutions/nopCommerce.git /tmp/repro-BM-0092
smg scan /tmp/repro-BM-0092 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
