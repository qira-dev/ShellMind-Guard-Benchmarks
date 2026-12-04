# Benchmark Report — `BM-0790` (`klipper3d/klipper`)

- **Repository:** [klipper3d/klipper](https://github.com/klipper3d/klipper)
- **Pinned Commit:** [`e6c3e65fd583`](https://github.com/klipper3d/klipper/commit/e6c3e65fd583f2759f60dbec20a559e45d08fbd3)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W3`, `W3-D08-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:08:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 317 |
| **Symbols Indexed** | 2,494 |
| **Graph Edges** | 3,077 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,109 ms (3.11 s) |
| **Total Findings** | **26** |
| **Confirmed / Heuristic** | 4 / 16 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 26 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 13 |
| `SMG-HW-STACK` | 6 |
| `SMG-ENG-LEAK` | 3 |
| `SMG-PATH-001` | 3 |
| `SMG-CFG-TLS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/klipper3d/klipper.git /tmp/repro-BM-0790
smg scan /tmp/repro-BM-0790 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
