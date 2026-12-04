# Benchmark Report — `BM-0065` (`appwrite/appwrite`)

- **Repository:** [appwrite/appwrite](https://github.com/appwrite/appwrite)
- **Pinned Commit:** [`f2f121bacb20`](https://github.com/appwrite/appwrite/commit/f2f121bacb200c3f7668009b406c078edd6fe9c5)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:09:48Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,862 |
| **Symbols Indexed** | 8,488 |
| **Graph Edges** | 34,933 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 19,480 ms (19.48 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 3 / 2 |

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
| `SMG-PATH-001` | 4 |
| `SMG-CRYPTO-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/appwrite/appwrite.git /tmp/repro-BM-0065
smg scan /tmp/repro-BM-0065 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
