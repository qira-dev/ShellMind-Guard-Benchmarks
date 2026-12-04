# Benchmark Report — `BM-0668` (`RustCrypto/formats`)

- **Repository:** [RustCrypto/formats](https://github.com/RustCrypto/formats)
- **Pinned Commit:** [`b90098f2ce10`](https://github.com/RustCrypto/formats/commit/b90098f2ce10c85386fd7420baa4b2e02f890222)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W4`, `W4-D06-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:51:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 43 |
| **Symbols Indexed** | 243 |
| **Graph Edges** | 115 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 268 ms (0.27 s) |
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
git clone --depth 1 https://github.com/RustCrypto/formats.git /tmp/repro-BM-0668
smg scan /tmp/repro-BM-0668 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
