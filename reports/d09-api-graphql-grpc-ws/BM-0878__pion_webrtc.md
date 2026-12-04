# Benchmark Report — `BM-0878` (`pion/webrtc`)

- **Repository:** [pion/webrtc](https://github.com/pion/webrtc)
- **Pinned Commit:** [`a96521237741`](https://github.com/pion/webrtc/commit/a96521237741bee52dc330b4ddaaeccadae73614)
- **Domain:** `D09` — API: GraphQL, gRPC & WebSocket
- **Batch / Wave Origin:** `B15` (Wave `W4`, `W4-D09-17`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T22:18:51Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 215 |
| **Symbols Indexed** | 1,583 |
| **Graph Edges** | 3,361 |
| **Entry Routes** | 133 |
| **Wall-Clock Duration** | 1,994 ms (1.99 s) |
| **Total Findings** | **27** |
| **Confirmed / Heuristic** | 22 / 5 |

## Severity Breakdown

| Severity | Count |
| :--- | :---: |
| `CRITICAL` | 15 |
| `HIGH` | 4 |
| `MEDIUM` | 6 |
| `LOW` | 2 |
| `INFO` | 0 |

## Rule-ID Breakdown (Aggregate Counts Only)

| Rule ID | Count |
| :--- | :---: |
| `SMG-ENG-DEADLOCK` | 16 |
| `SMG-CFG-CORS` | 3 |
| `SMG-CFG-DOCKER` | 3 |
| `SMG-FE-ERR` | 3 |
| `SMG-DEP-001` | 2 |

## Reproduce Locally

```bash
git clone --depth 1 https://github.com/pion/webrtc.git /tmp/repro-BM-0878
smg scan /tmp/repro-BM-0878 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
