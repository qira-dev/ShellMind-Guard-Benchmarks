# Benchmark Report — `BM-0128` (`PrefectHQ/prefect`)

- **Repository:** [PrefectHQ/prefect](https://github.com/PrefectHQ/prefect)
- **Pinned Commit:** [`42dc77457ad1`](https://github.com/PrefectHQ/prefect/commit/42dc77457ad1f12b6bb55524c696ab8eda27be82)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W4`, `W4-D01-32`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:23:40Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 42 |
| **Symbols Indexed** | 543 |
| **Graph Edges** | 416 |
| **Entry Routes** | 189 |
| **Wall-Clock Duration** | 911 ms (0.91 s) |
| **Total Findings** | **12** |
| **Confirmed / Heuristic** | 12 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 12 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-AUTH-001` | 11 |
| `SMG-CFG-CORS` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/PrefectHQ/prefect.git /tmp/repro-BM-0128
smg scan /tmp/repro-BM-0128 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
