# Benchmark Report — `BM-0805` (`bluekitchen/btstack`)

- **Repository:** [bluekitchen/btstack](https://github.com/bluekitchen/btstack)
- **Pinned Commit:** [`80847419689c`](https://github.com/bluekitchen/btstack/commit/80847419689c627717684551d3dde0e8c47299cf)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W4`, `W4-D08-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:10:34Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1,085 |
| **Symbols Indexed** | 9,675 |
| **Graph Edges** | 18,580 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 21,981 ms (21.98 s) |
| **Total Findings** | **297** |
| **Confirmed / Heuristic** | 37 / 131 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 30 |
| `HIGH` | 255 |
| `MEDIUM` | 12 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 140 |
| `SMG-HW-STACK` | 129 |
| `SMG-ENG-LEAK` | 12 |
| `SMG-ENG-INT` | 7 |
| `SMG-HW-BOUNDS` | 6 |
| `SMG-PATH-001` | 2 |
| `SMG-HW-BOOT` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/bluekitchen/btstack.git /tmp/repro-BM-0805
smg scan /tmp/repro-BM-0805 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
