# Benchmark Report — `BM-0777` (`probe-rs/probe-rs`)

- **Repository:** [probe-rs/probe-rs](https://github.com/probe-rs/probe-rs)
- **Pinned Commit:** [`3ac228d7dd6f`](https://github.com/probe-rs/probe-rs/commit/3ac228d7dd6fa1e34f3d353e4789cbadde56ad91)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W2`, `W2-D08-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:06:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 69 |
| **Symbols Indexed** | 1,566 |
| **Graph Edges** | 1,788 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,749 ms (1.75 s) |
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
git clone --depth 1 https://github.com/probe-rs/probe-rs.git /tmp/repro-BM-0777
smg scan /tmp/repro-BM-0777 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
