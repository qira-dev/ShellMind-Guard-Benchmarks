# Benchmark Report — `BM-0838` (`Kong/kong`)

- **Repository:** [Kong/kong](https://github.com/Kong/kong)
- **Pinned Commit:** [`e329db8a35cc`](https://github.com/Kong/kong/commit/e329db8a35cce33dd88c74ca08dcd9bc8b8ed137)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W2`, `W2-D09-01`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:15:19Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 1 |
| **Symbols Indexed** | 0 |
| **Graph Edges** | 0 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 89 ms (0.09 s) |
| **Total Findings** | **0** |
| **Confirmed / Heuristic** | 0 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown

Zero findings reported on this snapshot.

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Kong/kong.git /tmp/repro-BM-0838
smg scan /tmp/repro-BM-0838 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
