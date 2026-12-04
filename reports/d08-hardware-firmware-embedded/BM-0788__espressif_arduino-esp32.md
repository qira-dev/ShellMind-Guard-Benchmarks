# Benchmark Report — `BM-0788` (`espressif/arduino-esp32`)

- **Repository:** [espressif/arduino-esp32](https://github.com/espressif/arduino-esp32)
- **Pinned Commit:** [`6793dff02773`](https://github.com/espressif/arduino-esp32/commit/6793dff02773fcccce2faee1296a8ac8c451be9e)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W3`, `W3-D08-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:07:52Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 133 |
| **Symbols Indexed** | 1,290 |
| **Graph Edges** | 2,384 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,235 ms (1.24 s) |
| **Total Findings** | **66** |
| **Confirmed / Heuristic** | 3 / 30 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 58 |
| `MEDIUM` | 5 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-HW-STACK` | 33 |
| `SMG-MEM-BOUNDS` | 25 |
| `SMG-ENG-LEAK` | 5 |
| `SMG-ENG-INT` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/espressif/arduino-esp32.git /tmp/repro-BM-0788
smg scan /tmp/repro-BM-0788 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
