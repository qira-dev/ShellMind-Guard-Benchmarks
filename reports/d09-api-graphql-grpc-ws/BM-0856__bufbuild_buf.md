# Benchmark Report — `BM-0856` (`bufbuild/buf`)

- **Repository:** [bufbuild/buf](https://github.com/bufbuild/buf)
- **Pinned Commit:** [`a45fae680351`](https://github.com/bufbuild/buf/commit/a45fae680351ae7606ecd3419328ced73e24559b)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W3`, `W3-D09-09`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:17:04Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 164 |
| **Symbols Indexed** | 1,290 |
| **Graph Edges** | 1,851 |
| **Entry Routes** | 12 |
| **Wall-Clock Duration** | 1,627 ms (1.63 s) |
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
git clone --depth 1 https://github.com/bufbuild/buf.git /tmp/repro-BM-0856
smg scan /tmp/repro-BM-0856 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
