# Benchmark Report — `BM-0683` (`RustCrypto/KDFs`)

- **Repository:** [RustCrypto/KDFs](https://github.com/RustCrypto/KDFs)
- **Pinned Commit:** [`75efa88fe8a8`](https://github.com/RustCrypto/KDFs/commit/75efa88fe8a836ba259e798016e9896e9f4ad555)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:52:41Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 3 |
| **Symbols Indexed** | 18 |
| **Graph Edges** | 7 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 153 ms (0.15 s) |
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
git clone --depth 1 https://github.com/RustCrypto/KDFs.git /tmp/repro-BM-0683
smg scan /tmp/repro-BM-0683 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
