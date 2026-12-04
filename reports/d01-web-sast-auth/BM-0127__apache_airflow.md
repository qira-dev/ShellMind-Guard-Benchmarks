# Benchmark Report — `BM-0127` (`apache/airflow`)

- **Repository:** [apache/airflow](https://github.com/apache/airflow)
- **Pinned Commit:** [`0a94b231a39f`](https://github.com/apache/airflow/commit/0a94b231a39ffe24e125f4091ac72dbe71234377)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W4`, `W4-D01-31`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:23:30Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 315 |
| **Symbols Indexed** | 1,551 |
| **Graph Edges** | 960 |
| **Entry Routes** | 250 |
| **Wall-Clock Duration** | 3,403 ms (3.40 s) |
| **Total Findings** | **90** |
| **Confirmed / Heuristic** | 22 / 68 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 10 |
| `HIGH` | 80 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CSRF-001` | 68 |
| `SMG-IDOR-001` | 10 |
| `SMG-SQLI-001` | 10 |
| `SMG-AUTH-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/apache/airflow.git /tmp/repro-BM-0127
smg scan /tmp/repro-BM-0127 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
