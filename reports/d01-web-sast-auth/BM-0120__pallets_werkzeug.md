# Benchmark Report — `BM-0120` (`pallets/werkzeug`)

- **Repository:** [pallets/werkzeug](https://github.com/pallets/werkzeug)
- **Pinned Commit:** [`0f43c6ebd426`](https://github.com/pallets/werkzeug/commit/0f43c6ebd426039e4b99ec22535c2c8a2ec2f69f)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-24`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:16:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 55 |
| **Symbols Indexed** | 1,176 |
| **Graph Edges** | 862 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,464 ms (1.46 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 1 / 0 |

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
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/pallets/werkzeug.git /tmp/repro-BM-0120
smg scan /tmp/repro-BM-0120 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
