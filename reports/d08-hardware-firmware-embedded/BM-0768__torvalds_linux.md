# Benchmark Report — `BM-0768` (`torvalds/linux`)

- **Repository:** [torvalds/linux](https://github.com/torvalds/linux)
- **Pinned Commit:** [`c3500c5ef648`](https://github.com/torvalds/linux/commit/c3500c5ef648855b0063e763d3847688fe68711d)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W2`, `W2-D08-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:04:44Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 81 |
| **Symbols Indexed** | 900 |
| **Graph Edges** | 1,310 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,519 ms (4.52 s) |
| **Total Findings** | **42** |
| **Confirmed / Heuristic** | 14 / 27 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 7 |
| `HIGH` | 35 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 31 |
| `SMG-HW-TYPESTATE` | 7 |
| `SMG-HW-BOUNDS` | 3 |
| `SMG-HW-STACK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/torvalds/linux.git /tmp/repro-BM-0768
smg scan /tmp/repro-BM-0768 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
