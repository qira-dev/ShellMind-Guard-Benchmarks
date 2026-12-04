# Benchmark Report — `BM-0772` (`ArduPilot/ardupilot`)

- **Repository:** [ArduPilot/ardupilot](https://github.com/ArduPilot/ardupilot)
- **Pinned Commit:** [`372f21f6f5a4`](https://github.com/ArduPilot/ardupilot/commit/372f21f6f5a4d1a6077411f954d63ad8c2c97e86)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W2`, `W2-D08-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:06:02Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 104 |
| **Symbols Indexed** | 695 |
| **Graph Edges** | 520 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,180 ms (4.18 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 0 / 8 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 4 |
| `MEDIUM` | 4 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 4 |
| `SMG-MEM-BOUNDS` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/ArduPilot/ardupilot.git /tmp/repro-BM-0772
smg scan /tmp/repro-BM-0772 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
