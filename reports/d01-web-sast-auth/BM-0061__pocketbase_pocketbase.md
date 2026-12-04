# Benchmark Report — `BM-0061` (`pocketbase/pocketbase`)

- **Repository:** [pocketbase/pocketbase](https://github.com/pocketbase/pocketbase)
- **Pinned Commit:** [`7f2773ec234b`](https://github.com/pocketbase/pocketbase/commit/7f2773ec234b62d0b80ca47c508397cb3d0da3ea)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W3`, `W3-D01-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:07:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 116 |
| **Symbols Indexed** | 1,227 |
| **Graph Edges** | 3,762 |
| **Entry Routes** | 87 |
| **Wall-Clock Duration** | 2,271 ms (2.27 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 5 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 4 |
| `SMG-ENG-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/pocketbase/pocketbase.git /tmp/repro-BM-0061
smg scan /tmp/repro-BM-0061 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
