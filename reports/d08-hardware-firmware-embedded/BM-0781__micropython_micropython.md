# Benchmark Report — `BM-0781` (`micropython/micropython`)

- **Repository:** [micropython/micropython](https://github.com/micropython/micropython)
- **Pinned Commit:** [`cb9c46b274a3`](https://github.com/micropython/micropython/commit/cb9c46b274a3eb114c114f55e23d859885c8f68b)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W3`, `W3-D08-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:07:06Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 898 |
| **Symbols Indexed** | 4,273 |
| **Graph Edges** | 7,138 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,036 ms (5.04 s) |
| **Total Findings** | **257** |
| **Confirmed / Heuristic** | 9 / 56 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 8 |
| `HIGH` | 247 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-HW-LINKER` | 145 |
| `SMG-HW-STACK` | 47 |
| `SMG-MEM-BOUNDS` | 46 |
| `SMG-HW-DMA` | 9 |
| `SMG-HW-BOOT` | 4 |
| `SMG-ENG-LEAK` | 2 |
| `SMG-HW-TOCTOU` | 2 |
| `SMG-ENG-INT` | 1 |
| `SMG-HW-BOUNDS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/micropython/micropython.git /tmp/repro-BM-0781
smg scan /tmp/repro-BM-0781 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
