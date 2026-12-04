# Benchmark Report — `BM-0436` (`briansmith/ring`)

- **Repository:** [briansmith/ring](https://github.com/briansmith/ring)
- **Pinned Commit:** [`b287c58f1dc2`](https://github.com/briansmith/ring/commit/b287c58f1dc2764e98c7c48583c2726ded52e6c7)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W1`, `D04-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:11:46Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 261 |
| **Symbols Indexed** | 1,262 |
| **Graph Edges** | 2,190 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,983 ms (1.98 s) |
| **Total Findings** | **13** |
| **Confirmed / Heuristic** | 6 / 7 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 11 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 13 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/briansmith/ring.git /tmp/repro-BM-0436
smg scan /tmp/repro-BM-0436 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
