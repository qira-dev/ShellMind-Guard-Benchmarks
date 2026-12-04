# Benchmark Report — `BM-0690` (`tpm2-software/tpm2-tss`)

- **Repository:** [tpm2-software/tpm2-tss](https://github.com/tpm2-software/tpm2-tss)
- **Pinned Commit:** [`d6aec0307642`](https://github.com/tpm2-software/tpm2-tss/commit/d6aec0307642ad2ca6b28acb7e03515a96b6858d)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:53:06Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 138 |
| **Symbols Indexed** | 539 |
| **Graph Edges** | 1,427 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,469 ms (1.47 s) |
| **Total Findings** | **97** |
| **Confirmed / Heuristic** | 0 / 97 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 96 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 96 |
| `SMG-MEM-BOUNDS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/tpm2-software/tpm2-tss.git /tmp/repro-BM-0690
smg scan /tmp/repro-BM-0690 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
