# Benchmark Report — `BM-0783` (`betaflight/betaflight`)

- **Repository:** [betaflight/betaflight](https://github.com/betaflight/betaflight)
- **Pinned Commit:** [`d19c53149479`](https://github.com/betaflight/betaflight/commit/d19c531494795ffb7ab410834d95108be592aec4)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W3`, `W3-D08-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:07:24Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 365 |
| **Symbols Indexed** | 2,293 |
| **Graph Edges** | 2,934 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,223 ms (2.22 s) |
| **Total Findings** | **9** |
| **Confirmed / Heuristic** | 0 / 9 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 9 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 9 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/betaflight/betaflight.git /tmp/repro-BM-0783
smg scan /tmp/repro-BM-0783 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
