# Benchmark Report — `BM-0008` (`grafana/grafana`)

- **Repository:** [grafana/grafana](https://github.com/grafana/grafana)
- **Pinned Commit:** [`d522009893c1`](https://github.com/grafana/grafana/commit/d522009893c14e6b06e0941e18ce35201fef1849)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T19:56:49Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 693 |
| **Symbols Indexed** | 3,147 |
| **Graph Edges** | 3,732 |
| **Entry Routes** | 325 |
| **Wall-Clock Duration** | 5,665 ms (5.67 s) |
| **Total Findings** | **32** |
| **Confirmed / Heuristic** | 10 / 22 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 5 |
| `MEDIUM` | 4 |
| `LOW` | 23 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 21 |
| `SMG-FE-TABNAB` | 5 |
| `SMG-XSS-001` | 4 |
| `SMG-AUTH-001` | 1 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/grafana/grafana.git /tmp/repro-BM-0008
smg scan /tmp/repro-BM-0008 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
