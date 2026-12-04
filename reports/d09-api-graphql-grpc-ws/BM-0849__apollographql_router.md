# Benchmark Report — `BM-0849` (`apollographql/router`)

- **Repository:** [apollographql/router](https://github.com/apollographql/router)
- **Pinned Commit:** [`acd79c9eb684`](https://github.com/apollographql/router/commit/acd79c9eb684e1bd63e1ef4a7f47ce1ade45eb29)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W3`, `W3-D09-02`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:16:11Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 770 |
| **Symbols Indexed** | 5,235 |
| **Graph Edges** | 6,022 |
| **Entry Routes** | 14 |
| **Wall-Clock Duration** | 12,500 ms (12.50 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 1 / 3 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 1 |
| `MEDIUM` | 0 |
| `LOW` | 3 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 3 |
| `SMG-CONC-DEADLOCK` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/apollographql/router.git /tmp/repro-BM-0849
smg scan /tmp/repro-BM-0849 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
