# Benchmark Report — `BM-0651` (`weidai11/cryptopp`)

- **Repository:** [weidai11/cryptopp](https://github.com/weidai11/cryptopp)
- **Pinned Commit:** [`5873a73a231c`](https://github.com/weidai11/cryptopp/commit/5873a73a231c95771f5bbf3466a484952fb22780)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W3`, `W3-D06-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:50:16Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 488 |
| **Symbols Indexed** | 4,550 |
| **Graph Edges** | 16,848 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 8,558 ms (8.56 s) |
| **Total Findings** | **100** |
| **Confirmed / Heuristic** | 1 / 99 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 99 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 99 |
| `SMG-ENG-INT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/weidai11/cryptopp.git /tmp/repro-BM-0651
smg scan /tmp/repro-BM-0651 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
