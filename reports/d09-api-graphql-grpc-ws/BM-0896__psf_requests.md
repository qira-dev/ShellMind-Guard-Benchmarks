# Benchmark Report — `BM-0896` (`psf/requests`)

- **Repository:** [psf/requests](https://github.com/psf/requests)
- **Pinned Commit:** [`76dfda3dbbe3`](https://github.com/psf/requests/commit/76dfda3dbbe33933fa68700320ad889a3b97aa6a)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W5`, `W5-D09-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:20:19Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 19 |
| **Symbols Indexed** | 268 |
| **Graph Edges** | 236 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 404 ms (0.40 s) |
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
git clone --depth 1 https://github.com/psf/requests.git /tmp/repro-BM-0896
smg scan /tmp/repro-BM-0896 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
