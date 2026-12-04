# Benchmark Report — `BM-0657` (`pq-crystals/dilithium`)

- **Repository:** [pq-crystals/dilithium](https://github.com/pq-crystals/dilithium)
- **Pinned Commit:** [`d35ba3fe5449`](https://github.com/pq-crystals/dilithium/commit/d35ba3fe5449bee3e6d43e1f296c3ca818bd36be)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W3`, `W3-D06-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:50:51Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 37 |
| **Symbols Indexed** | 131 |
| **Graph Edges** | 246 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 275 ms (0.28 s) |
| **Total Findings** | **7** |
| **Confirmed / Heuristic** | 4 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 6 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 5 |
| `SMG-MEM-BOUNDS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/pq-crystals/dilithium.git /tmp/repro-BM-0657
smg scan /tmp/repro-BM-0657 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
