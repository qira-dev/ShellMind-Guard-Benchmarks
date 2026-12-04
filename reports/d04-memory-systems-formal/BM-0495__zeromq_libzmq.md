# Benchmark Report — `BM-0495` (`zeromq/libzmq`)

- **Repository:** [zeromq/libzmq](https://github.com/zeromq/libzmq)
- **Pinned Commit:** [`46493370217a`](https://github.com/zeromq/libzmq/commit/46493370217ac135246617fa2f6ac819d8b61bfc)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-19`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:22:05Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 278 |
| **Symbols Indexed** | 1,926 |
| **Graph Edges** | 6,357 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 3,186 ms (3.19 s) |
| **Total Findings** | **73** |
| **Confirmed / Heuristic** | 3 / 70 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 56 |
| `MEDIUM` | 14 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 56 |
| `SMG-ENG-LEAK` | 14 |
| `SMG-ENG-INT` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/zeromq/libzmq.git /tmp/repro-BM-0495
smg scan /tmp/repro-BM-0495 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
