# Benchmark Report — `BM-0488` (`coredns/coredns`)

- **Repository:** [coredns/coredns](https://github.com/coredns/coredns)
- **Pinned Commit:** [`2f8e9a14f786`](https://github.com/coredns/coredns/commit/2f8e9a14f7868385607916f5c974107632de77ab)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:20:50Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 345 |
| **Symbols Indexed** | 1,715 |
| **Graph Edges** | 2,996 |
| **Entry Routes** | 5 |
| **Wall-Clock Duration** | 1,932 ms (1.93 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 2 / 6 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 1 |
| `MEDIUM` | 6 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 4 |
| `SMG-CRYPTO-001` | 2 |
| `SMG-ENG-DEADLOCK` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/coredns/coredns.git /tmp/repro-BM-0488
smg scan /tmp/repro-BM-0488 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
