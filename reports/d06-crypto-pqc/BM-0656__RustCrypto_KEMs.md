# Benchmark Report — `BM-0656` (`RustCrypto/KEMs`)

- **Repository:** [RustCrypto/KEMs](https://github.com/RustCrypto/KEMs)
- **Pinned Commit:** [`b26db85a9b44`](https://github.com/RustCrypto/KEMs/commit/b26db85a9b44e532a0167333ce34743b6886e22c)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W3`, `W3-D06-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:50:48Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 10 |
| **Symbols Indexed** | 97 |
| **Graph Edges** | 81 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 209 ms (0.21 s) |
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
git clone --depth 1 https://github.com/RustCrypto/KEMs.git /tmp/repro-BM-0656
smg scan /tmp/repro-BM-0656 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
