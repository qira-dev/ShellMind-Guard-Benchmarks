# Benchmark Report — `BM-0778` (`mcu-tools/mcuboot`)

- **Repository:** [mcu-tools/mcuboot](https://github.com/mcu-tools/mcuboot)
- **Pinned Commit:** [`e710785b93f6`](https://github.com/mcu-tools/mcuboot/commit/e710785b93f6160cc28f5c0843a68992def27af1)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W3`, `W3-D08-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:06:51Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 31 |
| **Symbols Indexed** | 245 |
| **Graph Edges** | 814 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 379 ms (0.38 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 0 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 3 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/mcu-tools/mcuboot.git /tmp/repro-BM-0778
smg scan /tmp/repro-BM-0778 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
