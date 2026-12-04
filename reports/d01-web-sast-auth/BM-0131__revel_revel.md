# Benchmark Report — `BM-0131` (`revel/revel`)

- **Repository:** [revel/revel](https://github.com/revel/revel)
- **Pinned Commit:** [`b05317527954`](https://github.com/revel/revel/commit/b053175279547526fe914932716bc313558df4bd)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W4`, `W4-D01-35`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:23:54Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 73 |
| **Symbols Indexed** | 674 |
| **Graph Edges** | 1,227 |
| **Entry Routes** | 11 |
| **Wall-Clock Duration** | 639 ms (0.64 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 5 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 4 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 5 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/revel/revel.git /tmp/repro-BM-0131
smg scan /tmp/repro-BM-0131 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
