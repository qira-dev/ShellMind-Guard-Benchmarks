# Benchmark Report — `BM-0655` (`RustCrypto/RSA`)

- **Repository:** [RustCrypto/RSA](https://github.com/RustCrypto/RSA)
- **Pinned Commit:** [`90fb18719b3b`](https://github.com/RustCrypto/RSA/commit/90fb18719b3bf1bcf3ed008e7cdc73d4d68bec5b)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W3`, `W3-D06-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:50:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 46 |
| **Symbols Indexed** | 374 |
| **Graph Edges** | 399 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 459 ms (0.46 s) |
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
| `SMG-SEC-KEY` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/RustCrypto/RSA.git /tmp/repro-BM-0655
smg scan /tmp/repro-BM-0655 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
