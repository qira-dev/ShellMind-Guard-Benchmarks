# Benchmark Report — `BM-0852` (`Netflix/dgs-framework`)

- **Repository:** [Netflix/dgs-framework](https://github.com/Netflix/dgs-framework)
- **Pinned Commit:** [`81decbb1182f`](https://github.com/Netflix/dgs-framework/commit/81decbb1182fff4cddb284cd755f9d06acbf76a4)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W3`, `W3-D09-05`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:16:48Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 80 |
| **Symbols Indexed** | 218 |
| **Graph Edges** | 434 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 496 ms (0.50 s) |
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
git clone --depth 1 https://github.com/Netflix/dgs-framework.git /tmp/repro-BM-0852
smg scan /tmp/repro-BM-0852 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
