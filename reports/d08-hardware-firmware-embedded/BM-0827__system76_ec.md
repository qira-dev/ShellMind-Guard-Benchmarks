# Benchmark Report — `BM-0827` (`system76/ec`)

- **Repository:** [system76/ec](https://github.com/system76/ec)
- **Pinned Commit:** [`8faf1c2c16e5`](https://github.com/system76/ec/commit/8faf1c2c16e54dd1ea0b605de7bd5684f5e77931)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W5`, `W5-D08-18`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:13:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 273 |
| **Symbols Indexed** | 562 |
| **Graph Edges** | 396 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,116 ms (1.12 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 2 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-HW-BOOT` | 2 |
| `SMG-CRYPTO-001` | 1 |
| `SMG-MEM-BOUNDS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/system76/ec.git /tmp/repro-BM-0827
smg scan /tmp/repro-BM-0827 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
