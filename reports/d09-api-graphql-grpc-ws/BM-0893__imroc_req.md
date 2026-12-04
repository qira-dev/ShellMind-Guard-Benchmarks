# Benchmark Report — `BM-0893` (`imroc/req`)

- **Repository:** [imroc/req](https://github.com/imroc/req)
- **Pinned Commit:** [`2affd4787737`](https://github.com/imroc/req/commit/2affd4787737e8315ff3ffd61a3388eda32d0755)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W5`, `W5-D09-14`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:20:07Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 118 |
| **Symbols Indexed** | 1,618 |
| **Graph Edges** | 2,712 |
| **Entry Routes** | 50 |
| **Wall-Clock Duration** | 1,605 ms (1.60 s) |
| **Total Findings** | **18** |
| **Confirmed / Heuristic** | 13 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 10 |
| `HIGH` | 7 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 9 |
| `SMG-DEP-001` | 4 |
| `SMG-SEC-ENV` | 2 |
| `SMG-SEC-KEY` | 2 |
| `SMG-ENG-LEAK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/imroc/req.git /tmp/repro-BM-0893
smg scan /tmp/repro-BM-0893 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
