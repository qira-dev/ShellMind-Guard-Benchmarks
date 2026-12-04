# Benchmark Report — `BM-0650` (`randombit/botan`)

- **Repository:** [randombit/botan](https://github.com/randombit/botan)
- **Pinned Commit:** [`2bf33f9e7e31`](https://github.com/randombit/botan/commit/2bf33f9e7e3188e54ae04f74480488a94fe4123e)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W3`, `W3-D06-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:50:06Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 425 |
| **Symbols Indexed** | 4,810 |
| **Graph Edges** | 9,326 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,182 ms (5.18 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/randombit/botan.git /tmp/repro-BM-0650
smg scan /tmp/repro-BM-0650 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
