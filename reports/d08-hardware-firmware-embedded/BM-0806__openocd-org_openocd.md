# Benchmark Report — `BM-0806` (`openocd-org/openocd`)

- **Repository:** [openocd-org/openocd](https://github.com/openocd-org/openocd)
- **Pinned Commit:** [`eda6152ee2eb`](https://github.com/openocd-org/openocd/commit/eda6152ee2ebcb9260ac08222cca48bfa235a4c9)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W4`, `W4-D08-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:11:03Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 380 |
| **Symbols Indexed** | 5,583 |
| **Graph Edges** | 10,234 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 8,192 ms (8.19 s) |
| **Total Findings** | **301** |
| **Confirmed / Heuristic** | 164 / 104 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 183 |
| `HIGH` | 57 |
| `MEDIUM` | 61 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-INT` | 115 |
| `SMG-MEM-BOUNDS` | 82 |
| `SMG-ENG-LEAK` | 67 |
| `SMG-HW-TYPESTATE` | 33 |
| `SMG-PATH-001` | 4 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/openocd-org/openocd.git /tmp/repro-BM-0806
smg scan /tmp/repro-BM-0806 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
