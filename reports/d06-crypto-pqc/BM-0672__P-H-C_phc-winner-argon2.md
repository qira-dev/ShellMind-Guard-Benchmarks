# Benchmark Report — `BM-0672` (`P-H-C/phc-winner-argon2`)

- **Repository:** [P-H-C/phc-winner-argon2](https://github.com/P-H-C/phc-winner-argon2)
- **Pinned Commit:** [`f57e61e19229`](https://github.com/P-H-C/phc-winner-argon2/commit/f57e61e19229e23c4445b85494dbf7c07de721cb)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W4`, `W4-D06-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:52:01Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 19 |
| **Symbols Indexed** | 102 |
| **Graph Edges** | 132 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 464 ms (0.46 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 2 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 3 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 3 |
| `SMG-ENG-INT` | 2 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/P-H-C/phc-winner-argon2.git /tmp/repro-BM-0672
smg scan /tmp/repro-BM-0672 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
