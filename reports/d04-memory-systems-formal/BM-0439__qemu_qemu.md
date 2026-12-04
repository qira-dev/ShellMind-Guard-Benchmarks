# Benchmark Report — `BM-0439` (`qemu/qemu`)

- **Repository:** [qemu/qemu](https://github.com/qemu/qemu)
- **Pinned Commit:** [`1774f2209b91`](https://github.com/qemu/qemu/commit/1774f2209b91274da1b83294a08ae1ab08995cd6)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W2`, `W2-D04-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:12:26Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 207 |
| **Symbols Indexed** | 3,825 |
| **Graph Edges** | 4,650 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,362 ms (4.36 s) |
| **Total Findings** | **49** |
| **Confirmed / Heuristic** | 14 / 35 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 14 |
| `HIGH` | 35 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 49 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/qemu/qemu.git /tmp/repro-BM-0439
smg scan /tmp/repro-BM-0439 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
