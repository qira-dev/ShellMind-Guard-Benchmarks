# Benchmark Report — `BM-0050` (`saleor/saleor`)

- **Repository:** [saleor/saleor](https://github.com/saleor/saleor)
- **Pinned Commit:** [`f2f4d44476e0`](https://github.com/saleor/saleor/commit/f2f4d44476e0237916c37ff3cffcda2e8b87af8e)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W2`, `W2-D01-22`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:05:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 431 |
| **Symbols Indexed** | 812 |
| **Graph Edges** | 743 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,223 ms (1.22 s) |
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
git clone --depth 1 https://github.com/saleor/saleor.git /tmp/repro-BM-0050
smg scan /tmp/repro-BM-0050 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
