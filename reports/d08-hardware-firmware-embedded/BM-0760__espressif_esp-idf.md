# Benchmark Report — `BM-0760` (`espressif/esp-idf`)

- **Repository:** [espressif/esp-idf](https://github.com/espressif/esp-idf)
- **Pinned Commit:** [`c5e77756710d`](https://github.com/espressif/esp-idf/commit/c5e77756710dae3ffa794b3c55698470e3c7d686)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W1`, `D08-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:01:16Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 7 |
| **Symbols Indexed** | 7 |
| **Graph Edges** | 3 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 306 ms (0.31 s) |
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
git clone --depth 1 https://github.com/espressif/esp-idf.git /tmp/repro-BM-0760
smg scan /tmp/repro-BM-0760 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
