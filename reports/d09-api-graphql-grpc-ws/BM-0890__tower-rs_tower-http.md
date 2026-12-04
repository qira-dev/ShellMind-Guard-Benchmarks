# Benchmark Report — `BM-0890` (`tower-rs/tower-http`)

- **Repository:** [tower-rs/tower-http](https://github.com/tower-rs/tower-http)
- **Pinned Commit:** [`8569ec8b99f6`](https://github.com/tower-rs/tower-http/commit/8569ec8b99f661eb0a4406a2e032504188d9f3fd)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W5`, `W5-D09-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:19:45Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 115 |
| **Symbols Indexed** | 1,028 |
| **Graph Edges** | 665 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 4,240 ms (4.24 s) |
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
git clone --depth 1 https://github.com/tower-rs/tower-http.git /tmp/repro-BM-0890
smg scan /tmp/repro-BM-0890 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
