# Benchmark Report — `BM-0842` (`99designs/gqlgen`)

- **Repository:** [99designs/gqlgen](https://github.com/99designs/gqlgen)
- **Pinned Commit:** [`4c4858a47825`](https://github.com/99designs/gqlgen/commit/4c4858a47825476d80ec62c23170f0da024e29d7)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W2`, `W2-D09-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:15:36Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 32 |
| **Symbols Indexed** | 206 |
| **Graph Edges** | 208 |
| **Entry Routes** | 21 |
| **Wall-Clock Duration** | 241 ms (0.24 s) |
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
git clone --depth 1 https://github.com/99designs/gqlgen.git /tmp/repro-BM-0842
smg scan /tmp/repro-BM-0842 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
