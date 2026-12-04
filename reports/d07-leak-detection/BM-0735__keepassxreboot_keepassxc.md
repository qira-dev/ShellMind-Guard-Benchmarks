# Benchmark Report — `BM-0735` (`keepassxreboot/keepassxc`)

- **Repository:** [keepassxreboot/keepassxc](https://github.com/keepassxreboot/keepassxc)
- **Pinned Commit:** [`2bc4c186808a`](https://github.com/keepassxreboot/keepassxc/commit/2bc4c186808a877226d3ec5bc1ed247d0dccc70e)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W4`, `W4-D07-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:58:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 79 |
| **Symbols Indexed** | 854 |
| **Graph Edges** | 1,993 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 878 ms (0.88 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/keepassxreboot/keepassxc.git /tmp/repro-BM-0735
smg scan /tmp/repro-BM-0735 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
