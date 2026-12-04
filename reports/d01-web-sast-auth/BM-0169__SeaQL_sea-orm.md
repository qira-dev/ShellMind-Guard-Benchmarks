# Benchmark Report — `BM-0169` (`SeaQL/sea-orm`)

- **Repository:** [SeaQL/sea-orm](https://github.com/SeaQL/sea-orm)
- **Pinned Commit:** [`f6fe07db018a`](https://github.com/SeaQL/sea-orm/commit/f6fe07db018abd24e26a605935ab2c1af322f6e1)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-28`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:28:58Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 13 |
| **Symbols Indexed** | 228 |
| **Graph Edges** | 192 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 676 ms (0.68 s) |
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
git clone --depth 1 https://github.com/SeaQL/sea-orm.git /tmp/repro-BM-0169
smg scan /tmp/repro-BM-0169 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
