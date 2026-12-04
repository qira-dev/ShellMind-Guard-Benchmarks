# Benchmark Report — `BM-0126` (`home-assistant/core`)

- **Repository:** [home-assistant/core](https://github.com/home-assistant/core)
- **Pinned Commit:** [`03973e7343c5`](https://github.com/home-assistant/core/commit/03973e7343c5c33152639b11161de1f83b05e3a3)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W4`, `W4-D01-30`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:23:17Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 44 |
| **Symbols Indexed** | 376 |
| **Graph Edges** | 217 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,390 ms (2.39 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-JWT-LOGIC` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/home-assistant/core.git /tmp/repro-BM-0126
smg scan /tmp/repro-BM-0126 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
