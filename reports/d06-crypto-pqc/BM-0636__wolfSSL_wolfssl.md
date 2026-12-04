# Benchmark Report — `BM-0636` (`wolfSSL/wolfssl`)

- **Repository:** [wolfSSL/wolfssl](https://github.com/wolfSSL/wolfssl)
- **Pinned Commit:** [`31b69197430f`](https://github.com/wolfSSL/wolfssl/commit/31b69197430f1d4ff1d210d54d3164d4535129d9)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W2`, `W2-D06-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:47:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 453 |
| **Symbols Indexed** | 11,983 |
| **Graph Edges** | 23,427 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 23,749 ms (23.75 s) |
| **Total Findings** | **155** |
| **Confirmed / Heuristic** | 100 / 15 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 65 |
| `HIGH` | 85 |
| `MEDIUM` | 5 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-HW-BOUNDS` | 60 |
| `SMG-HW-STACK` | 40 |
| `SMG-HW-TYPESTATE` | 18 |
| `SMG-ENG-DEADLOCK` | 14 |
| `SMG-MEM-BOUNDS` | 11 |
| `SMG-ENG-INT` | 5 |
| `SMG-ENG-LEAK` | 5 |
| `SMG-HW-CT` | 1 |
| `SMG-SEC-ENV` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/wolfSSL/wolfssl.git /tmp/repro-BM-0636
smg scan /tmp/repro-BM-0636 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
