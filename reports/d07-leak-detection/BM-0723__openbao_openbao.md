# Benchmark Report — `BM-0723` (`openbao/openbao`)

- **Repository:** [openbao/openbao](https://github.com/openbao/openbao)
- **Pinned Commit:** [`46655ee5f5c1`](https://github.com/openbao/openbao/commit/46655ee5f5c1fc0f3a0a04097e6aafb0c4f0c27d)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W3`, `W3-D07-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:57:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 433 |
| **Symbols Indexed** | 3,525 |
| **Graph Edges** | 7,680 |
| **Entry Routes** | 398 |
| **Wall-Clock Duration** | 8,192 ms (8.19 s) |
| **Total Findings** | **60** |
| **Confirmed / Heuristic** | 60 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 23 |
| `HIGH` | 37 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 58 |
| `SMG-CFG-CRYPTO` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/openbao/openbao.git /tmp/repro-BM-0723
smg scan /tmp/repro-BM-0723 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
