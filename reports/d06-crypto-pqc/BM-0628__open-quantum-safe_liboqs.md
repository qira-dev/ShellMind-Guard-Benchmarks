# Benchmark Report — `BM-0628` (`open-quantum-safe/liboqs`)

- **Repository:** [open-quantum-safe/liboqs](https://github.com/open-quantum-safe/liboqs)
- **Pinned Commit:** [`c6afe3649783`](https://github.com/open-quantum-safe/liboqs/commit/c6afe364978323eedd045038c94035ecb00cec38)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W1`, `D06-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:45:26Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 5,797 |
| **Symbols Indexed** | 27,854 |
| **Graph Edges** | 47,773 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 44,197 ms (44.20 s) |
| **Total Findings** | **1,512** |
| **Confirmed / Heuristic** | 11 / 1,501 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 11 |
| `HIGH` | 1,492 |
| `MEDIUM` | 9 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 1,491 |
| `SMG-ENG-INT` | 10 |
| `SMG-ENG-LEAK` | 9 |
| `SMG-PATH-001` | 1 |
| `SMG-ZIP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/open-quantum-safe/liboqs.git /tmp/repro-BM-0628
smg scan /tmp/repro-BM-0628 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
