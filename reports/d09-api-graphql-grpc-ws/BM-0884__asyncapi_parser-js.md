# Benchmark Report — `BM-0884` (`asyncapi/parser-js`)

- **Repository:** [asyncapi/parser-js](https://github.com/asyncapi/parser-js)
- **Pinned Commit:** [`0541953520cf`](https://github.com/asyncapi/parser-js/commit/0541953520cf08a56b93473f4ddc193bd00f458d)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W5`, `W5-D09-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:19:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 228 |
| **Symbols Indexed** | 1,114 |
| **Graph Edges** | 789 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 588 ms (0.59 s) |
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
git clone --depth 1 https://github.com/asyncapi/parser-js.git /tmp/repro-BM-0884
smg scan /tmp/repro-BM-0884 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
