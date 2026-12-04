# Benchmark Report — `BM-0876` (`gobwas/ws`)

- **Repository:** [gobwas/ws](https://github.com/gobwas/ws)
- **Pinned Commit:** [`c74a7c3cebd1`](https://github.com/gobwas/ws/commit/c74a7c3cebd1cb8dd0f913b7c1a25709192adbbb)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W4`, `W4-D09-15`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:18:38Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 48 |
| **Symbols Indexed** | 319 |
| **Graph Edges** | 466 |
| **Entry Routes** | 7 |
| **Wall-Clock Duration** | 403 ms (0.40 s) |
| **Total Findings** | **2** |
| **Confirmed / Heuristic** | 2 / 0 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 0 |
| `HIGH` | 0 |
| `MEDIUM` | 2 |
| `LOW` | 0 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-CFG-DOCKER` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/gobwas/ws.git /tmp/repro-BM-0876
smg scan /tmp/repro-BM-0876 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
