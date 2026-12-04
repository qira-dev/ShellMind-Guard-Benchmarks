# Benchmark Report — `BM-0791` (`qmk/qmk_firmware`)

- **Repository:** [qmk/qmk_firmware](https://github.com/qmk/qmk_firmware)
- **Pinned Commit:** [`261e936c14c7`](https://github.com/qmk/qmk_firmware/commit/261e936c14c7b732a2fd6c9bd2a5ac4f405a987f)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W3`, `W3-D08-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:08:12Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 841 |
| **Symbols Indexed** | 2,721 |
| **Graph Edges** | 3,110 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,032 ms (3.03 s) |
| **Total Findings** | **153** |
| **Confirmed / Heuristic** | 89 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 5 |
| `HIGH` | 148 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 89 |
| `SMG-HW-LINKER` | 46 |
| `SMG-HW-STACK` | 15 |
| `SMG-ENG-INT` | 1 |
| `SMG-HW-BOOT` | 1 |
| `SMG-HW-MMIO` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/qmk/qmk_firmware.git /tmp/repro-BM-0791
smg scan /tmp/repro-BM-0791 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
