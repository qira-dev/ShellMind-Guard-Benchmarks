# Benchmark Report — `BM-0632` (`RustCrypto/signatures`)

- **Repository:** [RustCrypto/signatures](https://github.com/RustCrypto/signatures)
- **Pinned Commit:** [`69d25bc5ba2f`](https://github.com/RustCrypto/signatures/commit/69d25bc5ba2f1512104e0341e1155801af28d053)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W1`, `D06-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:46:46Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 170 |
| **Symbols Indexed** | 826 |
| **Graph Edges** | 1,235 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,066 ms (1.07 s) |
| **Total Findings** | **28** |
| **Confirmed / Heuristic** | 22 / 6 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 22 |
| `MEDIUM` | 6 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 28 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/RustCrypto/signatures.git /tmp/repro-BM-0632
smg scan /tmp/repro-BM-0632 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
