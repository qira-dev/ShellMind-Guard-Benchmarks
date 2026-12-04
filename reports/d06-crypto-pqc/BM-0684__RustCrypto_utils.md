# Benchmark Report — `BM-0684` (`RustCrypto/utils`)

- **Repository:** [RustCrypto/utils](https://github.com/RustCrypto/utils)
- **Pinned Commit:** [`35a6396eb5fe`](https://github.com/RustCrypto/utils/commit/35a6396eb5fe144f16cf5c9315ef381d8fe4d8bf)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:52:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 6 |
| **Symbols Indexed** | 41 |
| **Graph Edges** | 106 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 301 ms (0.30 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 0 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/RustCrypto/utils.git /tmp/repro-BM-0684
smg scan /tmp/repro-BM-0684 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
