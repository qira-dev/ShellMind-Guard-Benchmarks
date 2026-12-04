# Benchmark Report — `BM-0705` (`stripe/stripe-python`)

- **Repository:** [stripe/stripe-python](https://github.com/stripe/stripe-python)
- **Pinned Commit:** [`659aa57bad2f`](https://github.com/stripe/stripe-python/commit/659aa57bad2f9749682759e2e0caf697135df504)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W1`, `D07-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:55:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,703 |
| **Symbols Indexed** | 6,488 |
| **Graph Edges** | 3,058 |
| **Entry Routes** | 10 |
| **Wall-Clock Duration** | 14,966 ms (14.97 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 5 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 7 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-PKCE` | 3 |
| `SMG-SQLI-MASS` | 3 |
| `SMG-AUTH-001` | 1 |
| `SMG-RACE-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/stripe/stripe-python.git /tmp/repro-BM-0705
smg scan /tmp/repro-BM-0705 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
