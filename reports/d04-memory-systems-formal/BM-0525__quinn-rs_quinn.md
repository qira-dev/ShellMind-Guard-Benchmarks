# Benchmark Report — `BM-0525` (`quinn-rs/quinn`)

- **Repository:** [quinn-rs/quinn](https://github.com/quinn-rs/quinn)
- **Pinned Commit:** [`6d92cde14ee7`](https://github.com/quinn-rs/quinn/commit/6d92cde14ee78b23c8dad8932373ecfdfc157bc6)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W5`, `W5-D04-21`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:25:16Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 53 |
| **Symbols Indexed** | 1,027 |
| **Graph Edges** | 1,182 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,518 ms (1.52 s) |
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
git clone --depth 1 https://github.com/quinn-rs/quinn.git /tmp/repro-BM-0525
smg scan /tmp/repro-BM-0525 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
