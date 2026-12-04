# Benchmark Report — `BM-0671` (`BLAKE3-team/BLAKE3`)

- **Repository:** [BLAKE3-team/BLAKE3](https://github.com/BLAKE3-team/BLAKE3)
- **Pinned Commit:** [`3d2992d47ca4`](https://github.com/BLAKE3-team/BLAKE3/commit/3d2992d47ca48a023da9f20dd458d1dadc3ab895)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W4`, `W4-D06-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:51:55Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 47 |
| **Symbols Indexed** | 572 |
| **Graph Edges** | 801 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,376 ms (1.38 s) |
| **Total Findings** | **67** |
| **Confirmed / Heuristic** | 2 / 65 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 67 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 65 |
| `SMG-ENG-LEAK` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/BLAKE3-team/BLAKE3.git /tmp/repro-BM-0671
smg scan /tmp/repro-BM-0671 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
