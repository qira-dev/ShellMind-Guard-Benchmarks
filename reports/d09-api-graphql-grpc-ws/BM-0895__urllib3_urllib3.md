# Benchmark Report — `BM-0895` (`urllib3/urllib3`)

- **Repository:** [urllib3/urllib3](https://github.com/urllib3/urllib3)
- **Pinned Commit:** [`90afd7d87cb3`](https://github.com/urllib3/urllib3/commit/90afd7d87cb348c16094cc24493971324be928a0)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W5`, `W5-D09-16`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:20:14Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 36 |
| **Symbols Indexed** | 514 |
| **Graph Edges** | 390 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 653 ms (0.65 s) |
| **Total Findings** | **3** |
| **Confirmed / Heuristic** | 3 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-TLS` | 2 |
| `SMG-FE-MSG` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/urllib3/urllib3.git /tmp/repro-BM-0895
smg scan /tmp/repro-BM-0895 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
