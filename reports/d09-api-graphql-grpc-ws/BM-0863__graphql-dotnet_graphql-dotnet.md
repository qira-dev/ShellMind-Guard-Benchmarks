# Benchmark Report — `BM-0863` (`graphql-dotnet/graphql-dotnet`)

- **Repository:** [graphql-dotnet/graphql-dotnet](https://github.com/graphql-dotnet/graphql-dotnet)
- **Pinned Commit:** [`f96115b0bb22`](https://github.com/graphql-dotnet/graphql-dotnet/commit/f96115b0bb22bf8beb989104dde574b8c12e822f)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W4`, `W4-D09-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:17:41Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 487 |
| **Symbols Indexed** | 1,580 |
| **Graph Edges** | 1,569 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,522 ms (2.52 s) |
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
git clone --depth 1 https://github.com/graphql-dotnet/graphql-dotnet.git /tmp/repro-BM-0863
smg scan /tmp/repro-BM-0863 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
