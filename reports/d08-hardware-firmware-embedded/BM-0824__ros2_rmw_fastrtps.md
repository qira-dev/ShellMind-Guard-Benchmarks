# Benchmark Report — `BM-0824` (`ros2/rmw_fastrtps`)

- **Repository:** [ros2/rmw_fastrtps](https://github.com/ros2/rmw_fastrtps)
- **Pinned Commit:** [`26f0573e47c0`](https://github.com/ros2/rmw_fastrtps/commit/26f0573e47c0268b4c1ed07dd39e49c94e595315)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W5`, `W5-D08-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:13:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 132 |
| **Symbols Indexed** | 405 |
| **Graph Edges** | 346 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 648 ms (0.65 s) |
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
git clone --depth 1 https://github.com/ros2/rmw_fastrtps.git /tmp/repro-BM-0824
smg scan /tmp/repro-BM-0824 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
