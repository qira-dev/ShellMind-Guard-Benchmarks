# Benchmark Report — `BM-0451` (`firecracker-microvm/firecracker`)

- **Repository:** [firecracker-microvm/firecracker](https://github.com/firecracker-microvm/firecracker)
- **Pinned Commit:** [`8af3fcf38e2b`](https://github.com/firecracker-microvm/firecracker/commit/8af3fcf38e2b6b0935a53f97403a69fb4ec8eefb)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W2`, `W2-D04-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:15:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 270 |
| **Symbols Indexed** | 2,923 |
| **Graph Edges** | 3,607 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,970 ms (2.97 s) |
| **Total Findings** | **16** |
| **Confirmed / Heuristic** | 4 / 12 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 15 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 11 |
| `SMG-ENG-DEADLOCK` | 4 |
| `SMG-DEP-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/firecracker-microvm/firecracker.git /tmp/repro-BM-0451
smg scan /tmp/repro-BM-0451 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
