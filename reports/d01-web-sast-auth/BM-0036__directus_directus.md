# Benchmark Report — `BM-0036` (`directus/directus`)

- **Repository:** [directus/directus](https://github.com/directus/directus)
- **Pinned Commit:** [`2395bac505d1`](https://github.com/directus/directus/commit/2395bac505d13257280d40bc449787e83d3f29cc)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:02:55Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 872 |
| **Symbols Indexed** | 2,510 |
| **Graph Edges** | 3,938 |
| **Entry Routes** | 261 |
| **Wall-Clock Duration** | 3,961 ms (3.96 s) |
| **Total Findings** | **55** |
| **Confirmed / Heuristic** | 50 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 53 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-SQLI-MASS` | 20 |
| `SMG-SSRF-REDIRECT` | 18 |
| `SMG-SSRF-001` | 5 |
| `SMG-CFG-CORS` | 2 |
| `SMG-CFG-JWT-LOGIC` | 2 |
| `SMG-CSRF-001` | 2 |
| `SMG-HTTP-SMUGGLE` | 2 |
| `SMG-SQLI-001` | 2 |
| `SMG-AUTH-001` | 1 |
| `SMG-CRYPTO-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/directus/directus.git /tmp/repro-BM-0036
smg scan /tmp/repro-BM-0036 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
