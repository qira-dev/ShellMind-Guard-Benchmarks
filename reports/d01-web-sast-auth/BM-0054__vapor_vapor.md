# Benchmark Report — `BM-0054` (`vapor/vapor`)

- **Repository:** [vapor/vapor](https://github.com/vapor/vapor)
- **Pinned Commit:** [`098aabfec8e3`](https://github.com/vapor/vapor/commit/098aabfec8e30ae8dc47da942b6ae7f3b174a52a)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-26`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:06:20Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 175 |
| **Symbols Indexed** | 594 |
| **Graph Edges** | 803 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,276 ms (1.28 s) |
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
git clone --depth 1 https://github.com/vapor/vapor.git /tmp/repro-BM-0054
smg scan /tmp/repro-BM-0054 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
