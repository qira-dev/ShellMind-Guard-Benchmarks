# Benchmark Report — `BM-0894` (`encode/httpx`)

- **Repository:** [encode/httpx](https://github.com/encode/httpx)
- **Pinned Commit:** [`e347fb5e93b9`](https://github.com/encode/httpx/commit/e347fb5e93b91f7cf63a575f595f33db8d90fe20)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W5`, `W5-D09-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:20:10Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 23 |
| **Symbols Indexed** | 446 |
| **Graph Edges** | 276 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 497 ms (0.50 s) |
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
git clone --depth 1 https://github.com/encode/httpx.git /tmp/repro-BM-0894
smg scan /tmp/repro-BM-0894 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
