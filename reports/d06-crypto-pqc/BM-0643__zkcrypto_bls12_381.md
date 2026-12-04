# Benchmark Report — `BM-0643` (`zkcrypto/bls12_381`)

- **Repository:** [zkcrypto/bls12_381](https://github.com/zkcrypto/bls12_381)
- **Pinned Commit:** [`24f6b89ce906`](https://github.com/zkcrypto/bls12_381/commit/24f6b89ce9060303f0986ab0f22db423104927cf)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W2`, `W2-D06-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:49:24Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 42 |
| **Symbols Indexed** | 477 |
| **Graph Edges** | 761 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 760 ms (0.76 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 0 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/zkcrypto/bls12_381.git /tmp/repro-BM-0643
smg scan /tmp/repro-BM-0643 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
