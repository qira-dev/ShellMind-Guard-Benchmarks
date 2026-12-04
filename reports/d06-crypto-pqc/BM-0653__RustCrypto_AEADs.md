# Benchmark Report — `BM-0653` (`RustCrypto/AEADs`)

- **Repository:** [RustCrypto/AEADs](https://github.com/RustCrypto/AEADs)
- **Pinned Commit:** [`1ad331608610`](https://github.com/RustCrypto/AEADs/commit/1ad3316086100abe545d3233bf30065fa54d78f7)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W3`, `W3-D06-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:50:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 3 |
| **Symbols Indexed** | 17 |
| **Graph Edges** | 9 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 109 ms (0.11 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/RustCrypto/AEADs.git /tmp/repro-BM-0653
smg scan /tmp/repro-BM-0653 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
