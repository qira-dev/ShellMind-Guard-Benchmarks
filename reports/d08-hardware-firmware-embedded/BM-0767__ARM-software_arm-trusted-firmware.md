# Benchmark Report — `BM-0767` (`ARM-software/arm-trusted-firmware`)

- **Repository:** [ARM-software/arm-trusted-firmware](https://github.com/ARM-software/arm-trusted-firmware)
- **Pinned Commit:** [`87cc23006627`](https://github.com/ARM-software/arm-trusted-firmware/commit/87cc230066271910096e025cf07376dba6c361d8)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W1`, `D08-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:04:40Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 28 |
| **Symbols Indexed** | 87 |
| **Graph Edges** | 70 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 250 ms (0.25 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ARM-software/arm-trusted-firmware.git /tmp/repro-BM-0767
smg scan /tmp/repro-BM-0767 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
