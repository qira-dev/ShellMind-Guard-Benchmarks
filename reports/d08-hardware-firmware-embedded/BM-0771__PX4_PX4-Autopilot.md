# Benchmark Report — `BM-0771` (`PX4/PX4-Autopilot`)

- **Repository:** [PX4/PX4-Autopilot](https://github.com/PX4/PX4-Autopilot)
- **Pinned Commit:** [`9462e03300f7`](https://github.com/PX4/PX4-Autopilot/commit/9462e03300f73801ae9b03f0d9c5b5e33227a178)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W2`, `W2-D08-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:05:53Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 449 |
| **Symbols Indexed** | 3,929 |
| **Graph Edges** | 4,132 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,994 ms (3.99 s) |
| **Total Findings** | **48** |
| **Confirmed / Heuristic** | 30 / 18 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 42 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 26 |
| `SMG-MEM-BOUNDS` | 20 |
| `SMG-ENG-LEAK` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/PX4/PX4-Autopilot.git /tmp/repro-BM-0771
smg scan /tmp/repro-BM-0771 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
