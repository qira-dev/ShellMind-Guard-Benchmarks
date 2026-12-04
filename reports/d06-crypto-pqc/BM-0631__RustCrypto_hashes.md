# Benchmark Report — `BM-0631` (`RustCrypto/hashes`)

- **Repository:** [RustCrypto/hashes](https://github.com/RustCrypto/hashes)
- **Pinned Commit:** [`13ef79150e1b`](https://github.com/RustCrypto/hashes/commit/13ef79150e1b74efbd69e219b67902f98249841f)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W1`, `D06-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:46:39Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 218 |
| **Symbols Indexed** | 454 |
| **Graph Edges** | 368 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 845 ms (0.84 s) |
| **Total Findings** | **23** |
| **Confirmed / Heuristic** | 4 / 19 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 20 |
| `MEDIUM` | 3 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 15 |
| `SMG-CICD-002` | 7 |
| `SMG-ENG-INT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/RustCrypto/hashes.git /tmp/repro-BM-0631
smg scan /tmp/repro-BM-0631 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
