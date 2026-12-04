# Benchmark Report — `BM-0666` (`RustCrypto/traits`)

- **Repository:** [RustCrypto/traits](https://github.com/RustCrypto/traits)
- **Pinned Commit:** [`6c1eab1e083d`](https://github.com/RustCrypto/traits/commit/6c1eab1e083dca513e2feda52a622ee9a3541262)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W4`, `W4-D06-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:51:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 31 |
| **Symbols Indexed** | 218 |
| **Graph Edges** | 148 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 278 ms (0.28 s) |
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
git clone --depth 1 https://github.com/RustCrypto/traits.git /tmp/repro-BM-0666
smg scan /tmp/repro-BM-0666 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
