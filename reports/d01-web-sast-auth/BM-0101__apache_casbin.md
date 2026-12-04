# Benchmark Report — `BM-0101` (`apache/casbin`)

- **Repository:** [apache/casbin](https://github.com/apache/casbin)
- **Pinned Commit:** [`fa4023fd7d02`](https://github.com/apache/casbin/commit/fa4023fd7d02d9b7d023515e76b19b3be637f613)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:14:37Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 203 |
| **Symbols Indexed** | 991 |
| **Graph Edges** | 1,601 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 1,296 ms (1.30 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 2 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 0 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 2 |
| `SMG-CICD-002` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/apache/casbin.git /tmp/repro-BM-0101
smg scan /tmp/repro-BM-0101 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
