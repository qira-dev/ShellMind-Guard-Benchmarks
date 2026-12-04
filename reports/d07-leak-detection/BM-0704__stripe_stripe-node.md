# Benchmark Report — `BM-0704` (`stripe/stripe-node`)

- **Repository:** [stripe/stripe-node](https://github.com/stripe/stripe-node)
- **Pinned Commit:** [`f4d501c787ee`](https://github.com/stripe/stripe-node/commit/f4d501c787eeba28ce1646711147d6a2c891cddc)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W1`, `D07-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:54:48Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 365 |
| **Symbols Indexed** | 1,127 |
| **Graph Edges** | 498 |
| **Entry Routes** | 7 |
| **Wall-Clock Duration** | 14,259 ms (14.26 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 5 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-RACE-001` | 3 |
| `SMG-AUTH-001` | 2 |
| `SMG-AUTH-PKCE` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/stripe/stripe-node.git /tmp/repro-BM-0704
smg scan /tmp/repro-BM-0704 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
