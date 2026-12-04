# Benchmark Report — `BM-0638` (`gnutls/gnutls`)

- **Repository:** [gnutls/gnutls](https://github.com/gnutls/gnutls)
- **Pinned Commit:** [`1c8c7eab79e9`](https://github.com/gnutls/gnutls/commit/1c8c7eab79e9a652e0e40fb86350bfaabfbf47e0)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W2`, `W2-D06-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:48:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 510 |
| **Symbols Indexed** | 4,196 |
| **Graph Edges** | 7,863 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 6,972 ms (6.97 s) |
| **Total Findings** | **100** |
| **Confirmed / Heuristic** | 8 / 92 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 6 |
| `HIGH` | 92 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 96 |
| `SMG-ENG-LEAK` | 3 |
| `SMG-PATH-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/gnutls/gnutls.git /tmp/repro-BM-0638
smg scan /tmp/repro-BM-0638 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
