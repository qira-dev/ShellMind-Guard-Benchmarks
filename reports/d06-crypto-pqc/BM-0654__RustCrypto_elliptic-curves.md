# Benchmark Report — `BM-0654` (`RustCrypto/elliptic-curves`)

- **Repository:** [RustCrypto/elliptic-curves](https://github.com/RustCrypto/elliptic-curves)
- **Pinned Commit:** [`d2313581d869`](https://github.com/RustCrypto/elliptic-curves/commit/d2313581d869f3808e34bdd8bd79f68e16e07b8a)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W3`, `W3-D06-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:50:39Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 41 |
| **Symbols Indexed** | 572 |
| **Graph Edges** | 1,198 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,478 ms (2.48 s) |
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
git clone --depth 1 https://github.com/RustCrypto/elliptic-curves.git /tmp/repro-BM-0654
smg scan /tmp/repro-BM-0654 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
