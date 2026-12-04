# Benchmark Report — `BM-0819` (`espressif/esp-matter`)

- **Repository:** [espressif/esp-matter](https://github.com/espressif/esp-matter)
- **Pinned Commit:** [`13bedd4eb29d`](https://github.com/espressif/esp-matter/commit/13bedd4eb29d2b7cdc6591f3b03a3eafc3ed2553)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W5`, `W5-D08-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:12:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 244 |
| **Symbols Indexed** | 4,929 |
| **Graph Edges** | 357,695 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 8,074 ms (8.07 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 0 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 2 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/espressif/esp-matter.git /tmp/repro-BM-0819
smg scan /tmp/repro-BM-0819 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
