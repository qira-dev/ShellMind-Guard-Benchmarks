# Benchmark Report — `BM-0882` (`Redocly/redoc`)

- **Repository:** [Redocly/redoc](https://github.com/Redocly/redoc)
- **Pinned Commit:** [`0bbf06176843`](https://github.com/Redocly/redoc/commit/0bbf0617684310b268fa6d6f66773e796898a411)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W5`, `W5-D09-03`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:19:09Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 80 |
| **Symbols Indexed** | 552 |
| **Graph Edges** | 933 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 2,011 ms (2.01 s) |
| **Total Findings** | **1** |
| **Confirmed / Heuristic** | 0 / 1 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 0 |
| `LOW` | 1 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-FE-ERR` | 1 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/Redocly/redoc.git /tmp/repro-BM-0882
smg scan /tmp/repro-BM-0882 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
