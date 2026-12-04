# Benchmark Report — `BM-0633` (`jedisct1/libsodium`)

- **Repository:** [jedisct1/libsodium](https://github.com/jedisct1/libsodium)
- **Pinned Commit:** [`8524e1f31294`](https://github.com/jedisct1/libsodium/commit/8524e1f3129409416e66cb27c921d44fb70b4c87)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W1`, `D06-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:47:01Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 487 |
| **Symbols Indexed** | 1,886 |
| **Graph Edges** | 1,806 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,482 ms (2.48 s) |
| **Total Findings** | **48** |
| **Confirmed / Heuristic** | 2 / 46 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 45 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 45 |
| `SMG-CMDI-001` | 1 |
| `SMG-ENG-INT` | 1 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/jedisct1/libsodium.git /tmp/repro-BM-0633
smg scan /tmp/repro-BM-0633 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
