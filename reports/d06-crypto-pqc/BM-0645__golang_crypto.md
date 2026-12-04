# Benchmark Report — `BM-0645` (`golang/crypto`)

- **Repository:** [golang/crypto](https://github.com/golang/crypto)
- **Pinned Commit:** [`d9f41beb107f`](https://github.com/golang/crypto/commit/d9f41beb107f72a03a80b3ff6323964684e481d1)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W2`, `W2-D06-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:49:34Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 45 |
| **Symbols Indexed** | 703 |
| **Graph Edges** | 2,364 |
| **Entry Routes** | 3 |
| **Wall-Clock Duration** | 916 ms (0.92 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 2 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CRYPTO-001` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/golang/crypto.git /tmp/repro-BM-0645
smg scan /tmp/repro-BM-0645 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
