# Benchmark Report — `BM-0641` (`dalek-cryptography/curve25519-dalek`)

- **Repository:** [dalek-cryptography/curve25519-dalek](https://github.com/dalek-cryptography/curve25519-dalek)
- **Pinned Commit:** [`015e476fa92a`](https://github.com/dalek-cryptography/curve25519-dalek/commit/015e476fa92ae2b12e4f4e9879ad9942ad95f2b1)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W2`, `W2-D06-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:49:15Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 59 |
| **Symbols Indexed** | 604 |
| **Graph Edges** | 583 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,430 ms (2.43 s) |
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
git clone --depth 1 https://github.com/dalek-cryptography/curve25519-dalek.git /tmp/repro-BM-0641
smg scan /tmp/repro-BM-0641 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
