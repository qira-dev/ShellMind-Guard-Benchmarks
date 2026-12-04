# Benchmark Report — `BM-0031` (`sveltejs/kit`)

- **Repository:** [sveltejs/kit](https://github.com/sveltejs/kit)
- **Pinned Commit:** [`e05a2ac5fcbb`](https://github.com/sveltejs/kit/commit/e05a2ac5fcbbd5450def62678f7b1748d769f50c)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:02:26Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 379 |
| **Symbols Indexed** | 1,420 |
| **Graph Edges** | 2,261 |
| **Entry Routes** | 3 |
| **Wall-Clock Duration** | 2,383 ms (2.38 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 1 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 1 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 2 |
| `SMG-CMDI-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/sveltejs/kit.git /tmp/repro-BM-0031
smg scan /tmp/repro-BM-0031 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
