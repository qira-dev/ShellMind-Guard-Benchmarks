# Benchmark Report — `BM-0800` (`meshtastic/firmware`)

- **Repository:** [meshtastic/firmware](https://github.com/meshtastic/firmware)
- **Pinned Commit:** [`6b3fd65ce853`](https://github.com/meshtastic/firmware/commit/6b3fd65ce8539c6f8c30125b56c172d55d0d0e26)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W4`, `W4-D08-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:10:11Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 147 |
| **Symbols Indexed** | 1,431 |
| **Graph Edges** | 2,633 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,615 ms (1.61 s) |
| **Total Findings** | **32** |
| **Confirmed / Heuristic** | 15 / 17 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 30 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 16 |
| `SMG-CFG-CORS` | 14 |
| `SMG-ENG-INT` | 1 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/meshtastic/firmware.git /tmp/repro-BM-0800
smg scan /tmp/repro-BM-0800 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
