# Benchmark Report — `BM-0680` (`RustCrypto/block-ciphers`)

- **Repository:** [RustCrypto/block-ciphers](https://github.com/RustCrypto/block-ciphers)
- **Pinned Commit:** [`9a84f2f8b581`](https://github.com/RustCrypto/block-ciphers/commit/9a84f2f8b581f62bcd00e16b5e11a2f6251916ee)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:52:31Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 27 |
| **Symbols Indexed** | 179 |
| **Graph Edges** | 94 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 262 ms (0.26 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 0 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 5 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/RustCrypto/block-ciphers.git /tmp/repro-BM-0680
smg scan /tmp/repro-BM-0680 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
