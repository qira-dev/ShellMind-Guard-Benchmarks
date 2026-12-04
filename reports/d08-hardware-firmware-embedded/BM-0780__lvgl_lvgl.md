# Benchmark Report — `BM-0780` (`lvgl/lvgl`)

- **Repository:** [lvgl/lvgl](https://github.com/lvgl/lvgl)
- **Pinned Commit:** [`ed86bc689af5`](https://github.com/lvgl/lvgl/commit/ed86bc689af5708ca97e943cc86e7b65b909a8c8)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W3`, `W3-D08-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:07:02Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 89 |
| **Symbols Indexed** | 1,657 |
| **Graph Edges** | 2,168 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,562 ms (1.56 s) |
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
git clone --depth 1 https://github.com/lvgl/lvgl.git /tmp/repro-BM-0780
smg scan /tmp/repro-BM-0780 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
