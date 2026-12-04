# Benchmark Report — `BM-0843` (`strawberry-graphql/strawberry`)

- **Repository:** [strawberry-graphql/strawberry](https://github.com/strawberry-graphql/strawberry)
- **Pinned Commit:** [`2f31e121d8b9`](https://github.com/strawberry-graphql/strawberry/commit/2f31e121d8b9b04ad21a8f7e008922ac8d2c4280)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W2`, `W2-D09-06`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:15:40Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 36 |
| **Symbols Indexed** | 249 |
| **Graph Edges** | 132 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 275 ms (0.28 s) |
| **Total Findings** | **6** |
| **Confirmed / Heuristic** | 0 / 6 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 6 |
| `MEDIUM` | 0 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-API-001` | 6 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/strawberry-graphql/strawberry.git /tmp/repro-BM-0843
smg scan /tmp/repro-BM-0843 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
