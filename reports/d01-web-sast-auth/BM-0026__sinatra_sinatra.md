# Benchmark Report — `BM-0026` (`sinatra/sinatra`)

- **Repository:** [sinatra/sinatra](https://github.com/sinatra/sinatra)
- **Pinned Commit:** [`2e3f79139154`](https://github.com/sinatra/sinatra/commit/2e3f79139154b8bfdaad7ad516f35dcb0e70446a)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B01` (Wave `W1`, `D01-26`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:01:55Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 89 |
| **Symbols Indexed** | 620 |
| **Graph Edges** | 698 |
| **Entry Routes** | 19 |
| **Wall-Clock Duration** | 487 ms (0.49 s) |
| **Total Findings** | **8** |
| **Confirmed / Heuristic** | 2 / 6 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 1 |
| `MEDIUM` | 6 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 6 |
| `SMG-CFG-TLS` | 1 |
| `SMG-CMDI-DESER` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/sinatra/sinatra.git /tmp/repro-BM-0026
smg scan /tmp/repro-BM-0026 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
