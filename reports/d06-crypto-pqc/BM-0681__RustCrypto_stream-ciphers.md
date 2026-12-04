# Benchmark Report — `BM-0681` (`RustCrypto/stream-ciphers`)

- **Repository:** [RustCrypto/stream-ciphers](https://github.com/RustCrypto/stream-ciphers)
- **Pinned Commit:** [`6ed73d673f46`](https://github.com/RustCrypto/stream-ciphers/commit/6ed73d673f46fcc33fde29c861e232e5568e8c7c)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:52:34Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 13 |
| **Symbols Indexed** | 101 |
| **Graph Edges** | 58 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 232 ms (0.23 s) |
| **Total Findings** | **30** |
| **Confirmed / Heuristic** | 0 / 30 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 30 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 30 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/RustCrypto/stream-ciphers.git /tmp/repro-BM-0681
smg scan /tmp/repro-BM-0681 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
