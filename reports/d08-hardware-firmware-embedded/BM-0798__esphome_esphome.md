# Benchmark Report — `BM-0798` (`esphome/esphome`)

- **Repository:** [esphome/esphome](https://github.com/esphome/esphome)
- **Pinned Commit:** [`0aaec304fbea`](https://github.com/esphome/esphome/commit/0aaec304fbeab88022830cf2d5fabca4ede24597)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W4`, `W4-D08-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:09:59Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 55 |
| **Symbols Indexed** | 2,161 |
| **Graph Edges** | 22,275 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,466 ms (2.47 s) |
| **Total Findings** | **12** |
| **Confirmed / Heuristic** | 0 / 12 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 12 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 12 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/esphome/esphome.git /tmp/repro-BM-0798
smg scan /tmp/repro-BM-0798 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
