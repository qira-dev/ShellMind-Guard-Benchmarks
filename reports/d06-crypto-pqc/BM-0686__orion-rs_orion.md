# Benchmark Report — `BM-0686` (`orion-rs/orion`)

- **Repository:** [orion-rs/orion](https://github.com/orion-rs/orion)
- **Pinned Commit:** [`5ae85399c879`](https://github.com/orion-rs/orion/commit/5ae85399c879443780047889e6793afd95b725eb)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:52:50Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 103 |
| **Symbols Indexed** | 1,267 |
| **Graph Edges** | 1,563 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,605 ms (1.60 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CRYPTO-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/orion-rs/orion.git /tmp/repro-BM-0686
smg scan /tmp/repro-BM-0686 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
