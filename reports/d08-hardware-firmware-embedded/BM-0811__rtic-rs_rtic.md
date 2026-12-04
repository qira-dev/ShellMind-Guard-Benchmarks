# Benchmark Report — `BM-0811` (`rtic-rs/rtic`)

- **Repository:** [rtic-rs/rtic](https://github.com/rtic-rs/rtic)
- **Pinned Commit:** [`53f11348705f`](https://github.com/rtic-rs/rtic/commit/53f11348705fdba37a4bb4c31e8a6dfc6f21ca64)
- **Domain:** `D08` — Hardware, Firmware & Embedded
- **Batch / Wave Origin:** `B14` (Wave `W5`, `W5-D08-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:11:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 9 |
| **Symbols Indexed** | 47 |
| **Graph Edges** | 13 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 122 ms (0.12 s) |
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
git clone --depth 1 https://github.com/rtic-rs/rtic.git /tmp/repro-BM-0811
smg scan /tmp/repro-BM-0811 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
