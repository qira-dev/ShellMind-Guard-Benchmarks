# Benchmark Report — `BM-0649` (`gpg/libgcrypt`)

- **Repository:** [gpg/libgcrypt](https://github.com/gpg/libgcrypt)
- **Pinned Commit:** [`0b6126786b5b`](https://github.com/gpg/libgcrypt/commit/0b6126786b5baec0dd4c82d273c129569bb31121)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W3`, `W3-D06-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:49:57Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 180 |
| **Symbols Indexed** | 2,183 |
| **Graph Edges** | 3,504 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,025 ms (4.03 s) |
| **Total Findings** | **61** |
| **Confirmed / Heuristic** | 2 / 59 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 60 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 61 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/gpg/libgcrypt.git /tmp/repro-BM-0649
smg scan /tmp/repro-BM-0649 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
