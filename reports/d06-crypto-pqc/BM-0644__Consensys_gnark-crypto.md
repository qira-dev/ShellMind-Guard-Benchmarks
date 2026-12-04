# Benchmark Report — `BM-0644` (`Consensys/gnark-crypto`)

- **Repository:** [Consensys/gnark-crypto](https://github.com/Consensys/gnark-crypto)
- **Pinned Commit:** [`f708dfb8e426`](https://github.com/Consensys/gnark-crypto/commit/f708dfb8e42663d9b60007334f382495d62512ad)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W2`, `W2-D06-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:49:26Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 115 |
| **Symbols Indexed** | 624 |
| **Graph Edges** | 2,012 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,305 ms (1.30 s) |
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
git clone --depth 1 https://github.com/Consensys/gnark-crypto.git /tmp/repro-BM-0644
smg scan /tmp/repro-BM-0644 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
