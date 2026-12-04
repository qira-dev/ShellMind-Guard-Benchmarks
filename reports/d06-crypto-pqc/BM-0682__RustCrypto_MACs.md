# Benchmark Report — `BM-0682` (`RustCrypto/MACs`)

- **Repository:** [RustCrypto/MACs](https://github.com/RustCrypto/MACs)
- **Pinned Commit:** [`753c4b6c0409`](https://github.com/RustCrypto/MACs/commit/753c4b6c040989f3f68672991fe7c87cf528f564)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:52:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 7 |
| **Symbols Indexed** | 41 |
| **Graph Edges** | 31 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 138 ms (0.14 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/RustCrypto/MACs.git /tmp/repro-BM-0682
smg scan /tmp/repro-BM-0682 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
