# Benchmark Report — `BM-0646` (`pyca/cryptography`)

- **Repository:** [pyca/cryptography](https://github.com/pyca/cryptography)
- **Pinned Commit:** [`36b661e480cf`](https://github.com/pyca/cryptography/commit/36b661e480cf01bca924e329a7701cd7f4773c16)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W2`, `W2-D06-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:49:39Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 120 |
| **Symbols Indexed** | 1,717 |
| **Graph Edges** | 3,192 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,529 ms (1.53 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 1 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 2 |
| `SMG-CRYPTO-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/pyca/cryptography.git /tmp/repro-BM-0646
smg scan /tmp/repro-BM-0646 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
