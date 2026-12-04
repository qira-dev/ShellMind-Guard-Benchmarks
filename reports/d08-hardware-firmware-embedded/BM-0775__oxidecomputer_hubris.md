# Benchmark Report — `BM-0775` (`oxidecomputer/hubris`)

- **Repository:** [oxidecomputer/hubris](https://github.com/oxidecomputer/hubris)
- **Pinned Commit:** [`bbc8ffc19204`](https://github.com/oxidecomputer/hubris/commit/bbc8ffc19204b000065845e725244f6d672560dc)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W2`, `W2-D08-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:06:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 441 |
| **Symbols Indexed** | 2,823 |
| **Graph Edges** | 3,323 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,140 ms (3.14 s) |
| **Total Findings** | **24** |
| **Confirmed / Heuristic** | 6 / 18 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 5 |
| `HIGH` | 19 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-INT` | 13 |
| `SMG-HW-BOOT` | 5 |
| `SMG-MEM-BOUNDS` | 5 |
| `SMG-CRYPTO-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/oxidecomputer/hubris.git /tmp/repro-BM-0775
smg scan /tmp/repro-BM-0775 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
