# Benchmark Report — `BM-0160` (`gotify/server`)

- **Repository:** [gotify/server](https://github.com/gotify/server)
- **Pinned Commit:** [`f9b1bc657254`](https://github.com/gotify/server/commit/f9b1bc6572545ab1aaec99c5d928d7708711233b)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-19`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:28:17Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 21 |
| **Symbols Indexed** | 159 |
| **Graph Edges** | 236 |
| **Entry Routes** | 4 |
| **Wall-Clock Duration** | 515 ms (0.52 s) |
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
git clone --depth 1 https://github.com/gotify/server.git /tmp/repro-BM-0160
smg scan /tmp/repro-BM-0160 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
