# Benchmark Report — `BM-0822` (`Proxmark/proxmark3`)

- **Repository:** [Proxmark/proxmark3](https://github.com/Proxmark/proxmark3)
- **Pinned Commit:** [`118eca80df79`](https://github.com/Proxmark/proxmark3/commit/118eca80df79f9bb6604f896faafeb2fd425893e)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W5`, `W5-D08-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:13:01Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 53 |
| **Symbols Indexed** | 475 |
| **Graph Edges** | 1,712 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 739 ms (0.74 s) |
| **Total Findings** | **44** |
| **Confirmed / Heuristic** | 8 / 36 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 42 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 44 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Proxmark/proxmark3.git /tmp/repro-BM-0822
smg scan /tmp/repro-BM-0822 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
