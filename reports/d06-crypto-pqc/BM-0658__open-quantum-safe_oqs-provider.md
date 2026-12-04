# Benchmark Report — `BM-0658` (`open-quantum-safe/oqs-provider`)

- **Repository:** [open-quantum-safe/oqs-provider](https://github.com/open-quantum-safe/oqs-provider)
- **Pinned Commit:** [`bad5f86689ab`](https://github.com/open-quantum-safe/oqs-provider/commit/bad5f86689abab20c4a2470cd571b383d3fc3671)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W3`, `W3-D06-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:50:55Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 13 |
| **Symbols Indexed** | 368 |
| **Graph Edges** | 314 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 673 ms (0.67 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 0 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 5 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/open-quantum-safe/oqs-provider.git /tmp/repro-BM-0658
smg scan /tmp/repro-BM-0658 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
