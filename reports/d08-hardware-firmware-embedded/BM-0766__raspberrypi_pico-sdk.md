# Benchmark Report — `BM-0766` (`raspberrypi/pico-sdk`)

- **Repository:** [raspberrypi/pico-sdk](https://github.com/raspberrypi/pico-sdk)
- **Pinned Commit:** [`079c6f390236`](https://github.com/raspberrypi/pico-sdk/commit/079c6f39023649b154152db30f1d781e884879bc)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W1`, `D08-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:04:29Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 790 |
| **Symbols Indexed** | 4,058 |
| **Graph Edges** | 5,102 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 6,241 ms (6.24 s) |
| **Total Findings** | **49** |
| **Confirmed / Heuristic** | 3 / 20 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 42 |
| `MEDIUM` | 5 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-HW-STACK` | 26 |
| `SMG-MEM-BOUNDS` | 14 |
| `SMG-CICD-002` | 3 |
| `SMG-ENG-LEAK` | 2 |
| `SMG-DOS-001` | 1 |
| `SMG-ENG-INT` | 1 |
| `SMG-SEC-ENV` | 1 |
| `SMG-SEC-KEY` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/raspberrypi/pico-sdk.git /tmp/repro-BM-0766
smg scan /tmp/repro-BM-0766 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
