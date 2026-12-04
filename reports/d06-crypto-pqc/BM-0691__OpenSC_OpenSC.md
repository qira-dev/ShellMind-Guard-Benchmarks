# Benchmark Report — `BM-0691` (`OpenSC/OpenSC`)

- **Repository:** [OpenSC/OpenSC](https://github.com/OpenSC/OpenSC)
- **Pinned Commit:** [`d0571189d079`](https://github.com/OpenSC/OpenSC/commit/d0571189d079253f5d6b219e06ba67bde3f68b28)
- **Domain:** `D06` — Cryptography & Post-Quantum
- **Batch / Wave Origin:** `B12` (Wave `W5`, `W5-D06-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:53:11Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 166 |
| **Symbols Indexed** | 2,333 |
| **Graph Edges** | 5,236 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,427 ms (4.43 s) |
| **Total Findings** | **212** |
| **Confirmed / Heuristic** | 44 / 168 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 42 |
| `HIGH` | 135 |
| `MEDIUM` | 35 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 142 |
| `SMG-ENG-LEAK` | 36 |
| `SMG-ENG-INT` | 33 |
| `SMG-PATH-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/OpenSC/OpenSC.git /tmp/repro-BM-0691
smg scan /tmp/repro-BM-0691 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
