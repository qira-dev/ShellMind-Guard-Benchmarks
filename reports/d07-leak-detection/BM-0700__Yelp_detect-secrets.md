# Benchmark Report — `BM-0700` (`Yelp/detect-secrets`)

- **Repository:** [Yelp/detect-secrets](https://github.com/Yelp/detect-secrets)
- **Pinned Commit:** [`5e141933554a`](https://github.com/Yelp/detect-secrets/commit/5e141933554a0b74e7341841f318be21e895339c)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W1`, `D07-03`)
- **Target Category:** `benchmark`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:54:06Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 126 |
| **Symbols Indexed** | 387 |
| **Graph Edges** | 310 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 451 ms (0.45 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 6 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 6 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-CRYPTO` | 3 |
| `SMG-CICD-002` | 2 |
| `SMG-CRYPTO-001` | 1 |
| `SMG-DOS-001` | 1 |
| `SMG-SEC-APIKEY` | 1 |
| `SMG-SEC-STRIPE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Yelp/detect-secrets.git /tmp/repro-BM-0700
smg scan /tmp/repro-BM-0700 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
