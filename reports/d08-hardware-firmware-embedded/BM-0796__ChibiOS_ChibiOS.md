# Benchmark Report — `BM-0796` (`ChibiOS/ChibiOS`)

- **Repository:** [ChibiOS/ChibiOS](https://github.com/ChibiOS/ChibiOS)
- **Pinned Commit:** [`fd2e59c34878`](https://github.com/ChibiOS/ChibiOS/commit/fd2e59c34878b1ef93ef5358f11fb5cc830027ff)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W4`, `W4-D08-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:09:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 51 |
| **Symbols Indexed** | 660 |
| **Graph Edges** | 496 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 513 ms (0.51 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 0 / 6 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 6 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 6 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ChibiOS/ChibiOS.git /tmp/repro-BM-0796
smg scan /tmp/repro-BM-0796 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
