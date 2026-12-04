# Benchmark Report — `BM-0673` (`open-quantum-safe/liboqs-python`)

- **Repository:** [open-quantum-safe/liboqs-python](https://github.com/open-quantum-safe/liboqs-python)
- **Pinned Commit:** [`7bda58456fc1`](https://github.com/open-quantum-safe/liboqs-python/commit/7bda58456fc155ab5b7a1dc62d204035345de9ba)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W4`, `W4-D06-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:52:07Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 4 |
| **Symbols Indexed** | 68 |
| **Graph Edges** | 65 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 223 ms (0.22 s) |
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
git clone --depth 1 https://github.com/open-quantum-safe/liboqs-python.git /tmp/repro-BM-0673
smg scan /tmp/repro-BM-0673 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
