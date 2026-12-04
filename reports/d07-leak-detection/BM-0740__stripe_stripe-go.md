# Benchmark Report — `BM-0740` (`stripe/stripe-go`)

- **Repository:** [stripe/stripe-go](https://github.com/stripe/stripe-go)
- **Pinned Commit:** [`15bcf99d5198`](https://github.com/stripe/stripe-go/commit/15bcf99d5198572c9b6e5ca32bce093e060e0de7)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W4`, `W4-D07-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:58:35Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 631 |
| **Symbols Indexed** | 4,504 |
| **Graph Edges** | 6,863 |
| **Entry Routes** | 21 |
| **Wall-Clock Duration** | 22,002 ms (22.00 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-RACE-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/stripe/stripe-go.git /tmp/repro-BM-0740
smg scan /tmp/repro-BM-0740 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
