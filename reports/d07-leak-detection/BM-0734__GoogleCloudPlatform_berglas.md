# Benchmark Report — `BM-0734` (`GoogleCloudPlatform/berglas`)

- **Repository:** [GoogleCloudPlatform/berglas](https://github.com/GoogleCloudPlatform/berglas)
- **Pinned Commit:** [`d0c72a0e5287`](https://github.com/GoogleCloudPlatform/berglas/commit/d0c72a0e52873b15c072fed3d3d773a3e460e221)
- **Domain:** `D07` — Hardcoded Leak Detection
- **Batch / Wave Origin:** `B13` (Wave `W4`, `W4-D07-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T21:58:06Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 22 |
| **Symbols Indexed** | 132 |
| **Graph Edges** | 137 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 295 ms (0.29 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/GoogleCloudPlatform/berglas.git /tmp/repro-BM-0734
smg scan /tmp/repro-BM-0734 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
