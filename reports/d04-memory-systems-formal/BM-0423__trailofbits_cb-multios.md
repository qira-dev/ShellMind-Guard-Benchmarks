# Benchmark Report — `BM-0423` (`trailofbits/cb-multios`)

- **Repository:** [trailofbits/cb-multios](https://github.com/trailofbits/cb-multios)
- **Pinned Commit:** [`810d7b24b1f6`](https://github.com/trailofbits/cb-multios/commit/810d7b24b1f62f56ef49b148fe155b0d0629cad2)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W1`, `D04-03`)
- **Target Category:** `vuln`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:08:19Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 113 |
| **Symbols Indexed** | 384 |
| **Graph Edges** | 525 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,039 ms (2.04 s) |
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
git clone --depth 1 https://github.com/trailofbits/cb-multios.git /tmp/repro-BM-0423
smg scan /tmp/repro-BM-0423 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
