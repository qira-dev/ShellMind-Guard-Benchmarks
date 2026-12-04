# Benchmark Report — `BM-0624` (`C2SP/wycheproof`)

- **Repository:** [C2SP/wycheproof](https://github.com/C2SP/wycheproof)
- **Pinned Commit:** [`c0cfeee06548`](https://github.com/C2SP/wycheproof/commit/c0cfeee0654850a5f407628a00381e6e685227cd)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W1`, `D06-01`)
- **Target Category:** `benchmark`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:44:58Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 85 |
| **Symbols Indexed** | 110 |
| **Graph Edges** | 191 |
| **Entry Routes** | 17 |
| **Wall-Clock Duration** | 283 ms (0.28 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 0 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/C2SP/wycheproof.git /tmp/repro-BM-0624
smg scan /tmp/repro-BM-0624 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
