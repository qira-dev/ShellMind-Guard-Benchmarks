# Benchmark Report — `BM-0776` (`esp-rs/esp-hal`)

- **Repository:** [esp-rs/esp-hal](https://github.com/esp-rs/esp-hal)
- **Pinned Commit:** [`4eafe04cc0af`](https://github.com/esp-rs/esp-hal/commit/4eafe04cc0afff0e1a971beaede14e58aa83632d)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W2`, `W2-D08-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:06:36Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 407 |
| **Symbols Indexed** | 7,710 |
| **Graph Edges** | 10,356 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 5,356 ms (5.36 s) |
| **Total Findings** | **54** |
| **Confirmed / Heuristic** | 4 / 50 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 54 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 31 |
| `SMG-ENG-INT` | 23 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/esp-rs/esp-hal.git /tmp/repro-BM-0776
smg scan /tmp/repro-BM-0776 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
