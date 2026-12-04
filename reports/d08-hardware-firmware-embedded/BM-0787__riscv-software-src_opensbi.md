# Benchmark Report — `BM-0787` (`riscv-software-src/opensbi`)

- **Repository:** [riscv-software-src/opensbi](https://github.com/riscv-software-src/opensbi)
- **Pinned Commit:** [`d0139edf3168`](https://github.com/riscv-software-src/opensbi/commit/d0139edf3168bb63df9b2a499e9031a1a8edd65e)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W3`, `W3-D08-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:07:48Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 61 |
| **Symbols Indexed** | 685 |
| **Graph Edges** | 1,051 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 575 ms (0.57 s) |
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
git clone --depth 1 https://github.com/riscv-software-src/opensbi.git /tmp/repro-BM-0787
smg scan /tmp/repro-BM-0787 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
