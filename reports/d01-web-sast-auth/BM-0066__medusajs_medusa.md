# Benchmark Report — `BM-0066` (`medusajs/medusa`)

- **Repository:** [medusajs/medusa](https://github.com/medusajs/medusa)
- **Pinned Commit:** [`db8de990b687`](https://github.com/medusajs/medusa/commit/db8de990b6870aa0b3b1dec081cfe44fe9b6002b)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:10:15Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 806 |
| **Symbols Indexed** | 1,386 |
| **Graph Edges** | 1,008 |
| **Entry Routes** | 500 |
| **Wall-Clock Duration** | 2,545 ms (2.54 s) |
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
git clone --depth 1 https://github.com/medusajs/medusa.git /tmp/repro-BM-0066
smg scan /tmp/repro-BM-0066 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
