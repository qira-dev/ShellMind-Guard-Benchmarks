# Benchmark Report — `BM-0637` (`Mbed-TLS/mbedtls`)

- **Repository:** [Mbed-TLS/mbedtls](https://github.com/Mbed-TLS/mbedtls)
- **Pinned Commit:** [`ae4c2b2532fe`](https://github.com/Mbed-TLS/mbedtls/commit/ae4c2b2532fee699f4b2d24011b87fc275e5f2de)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W2`, `W2-D06-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:47:59Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 48 |
| **Symbols Indexed** | 940 |
| **Graph Edges** | 1,515 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,367 ms (1.37 s) |
| **Total Findings** | **38** |
| **Confirmed / Heuristic** | 0 / 38 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 38 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 38 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Mbed-TLS/mbedtls.git /tmp/repro-BM-0637
smg scan /tmp/repro-BM-0637 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
