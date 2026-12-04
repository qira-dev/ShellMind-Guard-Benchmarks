# Benchmark Report — `BM-0834` (`hyperium/tonic`)

- **Repository:** [hyperium/tonic](https://github.com/hyperium/tonic)
- **Pinned Commit:** [`e2e8a57335fb`](https://github.com/hyperium/tonic/commit/e2e8a57335fb70bc06342b22ac2fb2414bd1a498)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W1`, `D09-07`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:14:13Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 572 |
| **Symbols Indexed** | 4,297 |
| **Graph Edges** | 6,122 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 6,382 ms (6.38 s) |
| **Total Findings** | **45** |
| **Confirmed / Heuristic** | 4 / 41 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 2 |
| `MEDIUM` | 41 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CICD-002` | 43 |
| `SMG-SEC-KEY` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/hyperium/tonic.git /tmp/repro-BM-0834
smg scan /tmp/repro-BM-0834 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
