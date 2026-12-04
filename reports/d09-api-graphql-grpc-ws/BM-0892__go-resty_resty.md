# Benchmark Report — `BM-0892` (`go-resty/resty`)

- **Repository:** [go-resty/resty](https://github.com/go-resty/resty)
- **Pinned Commit:** [`884689b62945`](https://github.com/go-resty/resty/commit/884689b629453cb9d5d279663c70303ed98aa8cc)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W5`, `W5-D09-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:19:59Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 31 |
| **Symbols Indexed** | 572 |
| **Graph Edges** | 861 |
| **Entry Routes** | 1 |
| **Wall-Clock Duration** | 2,575 ms (2.58 s) |
| **Total Findings** | **4** |
| **Confirmed / Heuristic** | 3 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 2 |
| `HIGH` | 1 |
| `MEDIUM` | 1 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 1 |
| `SMG-ENG-LEAK` | 1 |
| `SMG-SEC-ENV` | 1 |
| `SMG-SEC-KEY` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/go-resty/resty.git /tmp/repro-BM-0892
smg scan /tmp/repro-BM-0892 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
