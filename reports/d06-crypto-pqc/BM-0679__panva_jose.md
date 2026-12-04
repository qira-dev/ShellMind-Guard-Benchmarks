# Benchmark Report — `BM-0679` (`panva/jose`)

- **Repository:** [panva/jose](https://github.com/panva/jose)
- **Pinned Commit:** [`6c38c86fb165`](https://github.com/panva/jose/commit/6c38c86fb16575cf8e35af2e0767d26c41d95bea)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W4`, `W4-D06-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:52:27Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 47 |
| **Symbols Indexed** | 255 |
| **Graph Edges** | 407 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 394 ms (0.39 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-JWT-LOGIC` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/panva/jose.git /tmp/repro-BM-0679
smg scan /tmp/repro-BM-0679 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
