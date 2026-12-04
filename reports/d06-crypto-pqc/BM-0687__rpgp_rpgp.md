# Benchmark Report — `BM-0687` (`rpgp/rpgp`)

- **Repository:** [rpgp/rpgp](https://github.com/rpgp/rpgp)
- **Pinned Commit:** [`45e2b6850133`](https://github.com/rpgp/rpgp/commit/45e2b6850133d3f9a650784ea601d049c7dc901e)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:52:55Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 28 |
| **Symbols Indexed** | 287 |
| **Graph Edges** | 265 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 382 ms (0.38 s) |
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
git clone --depth 1 https://github.com/rpgp/rpgp.git /tmp/repro-BM-0687
smg scan /tmp/repro-BM-0687 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
