# Benchmark Report — `BM-0667` (`RustCrypto/password-hashes`)

- **Repository:** [RustCrypto/password-hashes](https://github.com/RustCrypto/password-hashes)
- **Pinned Commit:** [`b26f94fc39af`](https://github.com/RustCrypto/password-hashes/commit/b26f94fc39afe15839caef7d5dd1a505f2d10a4a)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W4`, `W4-D06-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:51:40Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 19 |
| **Symbols Indexed** | 133 |
| **Graph Edges** | 130 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 594 ms (0.59 s) |
| **Total Findings** | **17** |
| **Confirmed / Heuristic** | 0 / 17 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 17 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 17 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/RustCrypto/password-hashes.git /tmp/repro-BM-0667
smg scan /tmp/repro-BM-0667 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
