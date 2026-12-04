# Benchmark Report — `BM-0629` (`google/boringssl`)

- **Repository:** [google/boringssl](https://github.com/google/boringssl)
- **Pinned Commit:** [`28b35f3b3e55`](https://github.com/google/boringssl/commit/28b35f3b3e55ea27a855a513bfe68bace2d56d66)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W1`, `D06-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:46:19Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 388 |
| **Symbols Indexed** | 3,600 |
| **Graph Edges** | 6,582 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,166 ms (5.17 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 3 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/google/boringssl.git /tmp/repro-BM-0629
smg scan /tmp/repro-BM-0629 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
