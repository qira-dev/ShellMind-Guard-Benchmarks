# Benchmark Report — `BM-0891` (`seanmonstar/reqwest`)

- **Repository:** [seanmonstar/reqwest](https://github.com/seanmonstar/reqwest)
- **Pinned Commit:** [`11ea959bc35f`](https://github.com/seanmonstar/reqwest/commit/11ea959bc35f0b221afff7277ccc2388b05752b8)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W5`, `W5-D09-12`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:19:55Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 41 |
| **Symbols Indexed** | 1,007 |
| **Graph Edges** | 1,496 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 982 ms (0.98 s) |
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
git clone --depth 1 https://github.com/seanmonstar/reqwest.git /tmp/repro-BM-0891
smg scan /tmp/repro-BM-0891 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
