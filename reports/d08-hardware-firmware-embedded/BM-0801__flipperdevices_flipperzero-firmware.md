# Benchmark Report — `BM-0801` (`flipperdevices/flipperzero-firmware`)

- **Repository:** [flipperdevices/flipperzero-firmware](https://github.com/flipperdevices/flipperzero-firmware)
- **Pinned Commit:** [`be4fb60ebd1a`](https://github.com/flipperdevices/flipperzero-firmware/commit/be4fb60ebd1a37e6c7217093f7038694196e1723)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W4`, `W4-D08-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:10:16Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 299 |
| **Symbols Indexed** | 1,843 |
| **Graph Edges** | 1,813 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,017 ms (2.02 s) |
| **Total Findings** | **28** |
| **Confirmed / Heuristic** | 12 / 10 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 10 |
| `HIGH` | 9 |
| `MEDIUM` | 9 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-INT` | 10 |
| `SMG-ENG-LEAK` | 9 |
| `SMG-HW-STACK` | 6 |
| `SMG-MEM-BOUNDS` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/flipperdevices/flipperzero-firmware.git /tmp/repro-BM-0801
smg scan /tmp/repro-BM-0801 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
