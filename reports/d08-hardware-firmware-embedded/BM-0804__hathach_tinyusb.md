# Benchmark Report — `BM-0804` (`hathach/tinyusb`)

- **Repository:** [hathach/tinyusb](https://github.com/hathach/tinyusb)
- **Pinned Commit:** [`0f2cb706ad23`](https://github.com/hathach/tinyusb/commit/0f2cb706ad236a216d994fcf0e031df4c2a1d568)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W4`, `W4-D08-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:10:29Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 62 |
| **Symbols Indexed** | 1,032 |
| **Graph Edges** | 1,285 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,406 ms (1.41 s) |
| **Total Findings** | **14** |
| **Confirmed / Heuristic** | 0 / 14 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 14 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 14 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/hathach/tinyusb.git /tmp/repro-BM-0804
smg scan /tmp/repro-BM-0804 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
