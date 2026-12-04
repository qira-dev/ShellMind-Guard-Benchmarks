# Benchmark Report — `BM-0871` (`connectrpc/connect-es`)

- **Repository:** [connectrpc/connect-es](https://github.com/connectrpc/connect-es)
- **Pinned Commit:** [`5d124910ec4f`](https://github.com/connectrpc/connect-es/commit/5d124910ec4ff3c8e24d998684db82a2ea594b32)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W4`, `W4-D09-10`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:18:25Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 70 |
| **Symbols Indexed** | 224 |
| **Graph Edges** | 452 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 363 ms (0.36 s) |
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
git clone --depth 1 https://github.com/connectrpc/connect-es.git /tmp/repro-BM-0871
smg scan /tmp/repro-BM-0871 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
