# Benchmark Report — `BM-0816` (`ARM-software/CMSIS_5`)

- **Repository:** [ARM-software/CMSIS_5](https://github.com/ARM-software/CMSIS_5)
- **Pinned Commit:** [`55b19837f570`](https://github.com/ARM-software/CMSIS_5/commit/55b19837f5703e418ca37894d5745b1dc05e4c91)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W5`, `W5-D08-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:12:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 31 |
| **Symbols Indexed** | 1,067 |
| **Graph Edges** | 23 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,379 ms (1.38 s) |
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
git clone --depth 1 https://github.com/ARM-software/CMSIS_5.git /tmp/repro-BM-0816
smg scan /tmp/repro-BM-0816 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
