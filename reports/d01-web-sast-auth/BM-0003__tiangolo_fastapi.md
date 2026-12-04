# Benchmark Report — `BM-0003` (`tiangolo/fastapi`)

- **Repository:** [tiangolo/fastapi](https://github.com/tiangolo/fastapi)
- **Pinned Commit:** [`8e36534d99c0`](https://github.com/tiangolo/fastapi/commit/8e36534d99c08c75ee1cbaa76c2e902235bfe402)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T19:56:01Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 718 |
| **Symbols Indexed** | 1,849 |
| **Graph Edges** | 1,581 |
| **Entry Routes** | 502 |
| **Wall-Clock Duration** | 3,021 ms (3.02 s) |
| **Total Findings** | **44** |
| **Confirmed / Heuristic** | 4 / 40 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 4 |
| `MEDIUM` | 40 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 39 |
| `SMG-AUTH-001` | 4 |
| `SMG-FE-ERR` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/tiangolo/fastapi.git /tmp/repro-BM-0003
smg scan /tmp/repro-BM-0003 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
