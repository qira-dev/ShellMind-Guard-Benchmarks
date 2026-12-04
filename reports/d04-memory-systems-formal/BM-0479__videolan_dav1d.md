# Benchmark Report — `BM-0479` (`videolan/dav1d`)

- **Repository:** [videolan/dav1d](https://github.com/videolan/dav1d)
- **Pinned Commit:** [`61500164438e`](https://github.com/videolan/dav1d/commit/61500164438e63ba3869da4bbb34bf0889945dcb)
- **Domain:** `D04` — Memory, Systems & Formal Core
- **Batch / Wave Origin:** `B09` (Wave `W4`, `W4-D04-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:19:50Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 144 |
| **Symbols Indexed** | 618 |
| **Graph Edges** | 915 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,081 ms (2.08 s) |
| **Total Findings** | **16** |
| **Confirmed / Heuristic** | 11 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 3 |
| `HIGH` | 13 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 8 |
| `SMG-MEM-BOUNDS` | 5 |
| `SMG-ENG-INT` | 3 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/videolan/dav1d.git /tmp/repro-BM-0479
smg scan /tmp/repro-BM-0479 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
