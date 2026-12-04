# Benchmark Report — `BM-0635` (`pq-crystals/kyber`)

- **Repository:** [pq-crystals/kyber](https://github.com/pq-crystals/kyber)
- **Pinned Commit:** [`3edd5af59919`](https://github.com/pq-crystals/kyber/commit/3edd5af5991927164edd4aacebfcbee00b8064e7)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W1`, `D06-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:47:08Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 70 |
| **Symbols Indexed** | 187 |
| **Graph Edges** | 269 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 564 ms (0.56 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 3 / 6 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 8 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 5 |
| `SMG-ENG-LEAK` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/pq-crystals/kyber.git /tmp/repro-BM-0635
smg scan /tmp/repro-BM-0635 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
