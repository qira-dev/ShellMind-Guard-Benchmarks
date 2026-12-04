# Benchmark Report — `BM-0663` (`quictls/openssl`)

- **Repository:** [quictls/openssl](https://github.com/quictls/openssl)
- **Pinned Commit:** [`854e83a01918`](https://github.com/quictls/openssl/commit/854e83a0191843d43505b57801e2fd0c76c2c38d)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W4`, `W4-D06-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:51:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 57 |
| **Symbols Indexed** | 1,412 |
| **Graph Edges** | 1,283 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,404 ms (2.40 s) |
| **Total Findings** | **32** |
| **Confirmed / Heuristic** | 2 / 30 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 30 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 32 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/quictls/openssl.git /tmp/repro-BM-0663
smg scan /tmp/repro-BM-0663 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
