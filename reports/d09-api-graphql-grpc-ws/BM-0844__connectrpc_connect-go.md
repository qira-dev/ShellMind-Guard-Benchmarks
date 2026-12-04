# Benchmark Report — `BM-0844` (`connectrpc/connect-go`)

- **Repository:** [connectrpc/connect-go](https://github.com/connectrpc/connect-go)
- **Pinned Commit:** [`bd48e2dfb337`](https://github.com/connectrpc/connect-go/commit/bd48e2dfb3376fbb4559e8868eeaa5f233f279b6)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W2`, `W2-D09-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:15:44Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 71 |
| **Symbols Indexed** | 849 |
| **Graph Edges** | 1,642 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 1,479 ms (1.48 s) |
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
git clone --depth 1 https://github.com/connectrpc/connect-go.git /tmp/repro-BM-0844
smg scan /tmp/repro-BM-0844 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
