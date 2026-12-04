# Benchmark Report — `BM-0433` (`bytecodealliance/wasmtime`)

- **Repository:** [bytecodealliance/wasmtime](https://github.com/bytecodealliance/wasmtime)
- **Pinned Commit:** [`6a523e52ec8c`](https://github.com/bytecodealliance/wasmtime/commit/6a523e52ec8c14b5dfe1c131f4fb364aab86daae)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W1`, `D04-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:11:10Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 551 |
| **Symbols Indexed** | 9,045 |
| **Graph Edges** | 15,665 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 11,509 ms (11.51 s) |
| **Total Findings** | **103** |
| **Confirmed / Heuristic** | 5 / 98 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 100 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 100 |
| `SMG-ENG-INT` | 2 |
| `SMG-CRYPTO-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/bytecodealliance/wasmtime.git /tmp/repro-BM-0433
smg scan /tmp/repro-BM-0433 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
