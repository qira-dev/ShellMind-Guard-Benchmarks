# Benchmark Report — `BM-0386` (`LFDT-Lineth/lineth-monorepo`)

- **Repository:** [LFDT-Lineth/lineth-monorepo](https://github.com/LFDT-Lineth/lineth-monorepo)
- **Pinned Commit:** [`274470ad3a90`](https://github.com/LFDT-Lineth/lineth-monorepo/commit/274470ad3a90a38fec563cb9bb565032f0118d2f)
- **Domain:** `D03` — Web3 / Smart Contracts
- **Batch / Wave Origin:** `B07` (Wave `W4`, `W4-D03-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:05:18Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 198 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,135 ms (1.14 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-WEB3-ACCESS` | 1 |
| `SMG-WEB3-REPLAY` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/LFDT-Lineth/lineth-monorepo.git /tmp/repro-BM-0386
smg scan /tmp/repro-BM-0386 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
