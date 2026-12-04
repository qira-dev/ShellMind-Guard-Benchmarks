# Benchmark Report — `BM-0874` (`mochi-mqtt/server`)

- **Repository:** [mochi-mqtt/server](https://github.com/mochi-mqtt/server)
- **Pinned Commit:** [`5b7f94bde407`](https://github.com/mochi-mqtt/server/commit/5b7f94bde4072edf6db62b69345f9454cae4936f)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W4`, `W4-D09-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:18:33Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 59 |
| **Symbols Indexed** | 602 |
| **Graph Edges** | 943 |
| **Entry Routes** | 5 |
| **Wall-Clock Duration** | 1,524 ms (1.52 s) |
| **Total Findings** | **5** |
| **Confirmed / Heuristic** | 1 / 4 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 5 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 4 |
| `SMG-CFG-DOCKER` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/mochi-mqtt/server.git /tmp/repro-BM-0874
smg scan /tmp/repro-BM-0874 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
