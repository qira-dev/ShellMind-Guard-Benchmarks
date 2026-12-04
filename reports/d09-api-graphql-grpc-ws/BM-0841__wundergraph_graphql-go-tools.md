# Benchmark Report — `BM-0841` (`wundergraph/graphql-go-tools`)

- **Repository:** [wundergraph/graphql-go-tools](https://github.com/wundergraph/graphql-go-tools)
- **Pinned Commit:** [`3d8768637e62`](https://github.com/wundergraph/graphql-go-tools/commit/3d8768637e628fbd71b64e335dd127271f5444b6)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W2`, `W2-D09-04`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:15:31Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 136 |
| **Symbols Indexed** | 1,858 |
| **Graph Edges** | 3,184 |
| **Entry Routes** | 26 |
| **Wall-Clock Duration** | 1,858 ms (1.86 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 2 / 2 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 1 |
| `HIGH` | 1 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 2 |
| `SMG-ENG-LEAK` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/wundergraph/graphql-go-tools.git /tmp/repro-BM-0841
smg scan /tmp/repro-BM-0841 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
