# Benchmark Report — `BM-0836` (`websockets/ws`)

- **Repository:** [websockets/ws](https://github.com/websockets/ws)
- **Pinned Commit:** [`a617d08a6502`](https://github.com/websockets/ws/commit/a617d08a6502c947efd98daa2a898fff5c010095)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W1`, `D09-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:15:03Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 45 |
| **Symbols Indexed** | 154 |
| **Graph Edges** | 126 |
| **Entry Routes** | 2 |
| **Wall-Clock Duration** | 339 ms (0.34 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 2 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 3 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 2 |
| `SMG-CFG-PROTO` | 1 |
| `SMG-CFG-TLS` | 1 |
| `SMG-CSRF-001` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/websockets/ws.git /tmp/repro-BM-0836
smg scan /tmp/repro-BM-0836 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
