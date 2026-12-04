# Benchmark Report — `BM-0461` (`meta/zstd`)

- **Repository:** [meta/zstd](https://github.com/meta/zstd)
- **Pinned Commit:** [`22b038168854`](https://github.com/meta/zstd/commit/22b03816885414873edede24c02bbecbf075bfe0)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B08` (Wave `W3`, `W3-D04-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:17:02Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 33 |
| **Symbols Indexed** | 522 |
| **Graph Edges** | 816 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 739 ms (0.74 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-MEM-BOUNDS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/meta/zstd.git /tmp/repro-BM-0461
smg scan /tmp/repro-BM-0461 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
