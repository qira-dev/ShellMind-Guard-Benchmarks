# Benchmark Report — `BM-0109` (`hapijs/hapi`)

- **Repository:** [hapijs/hapi](https://github.com/hapijs/hapi)
- **Pinned Commit:** [`849671300603`](https://github.com/hapijs/hapi/commit/849671300603c6899882cd12143a84555f5250e7)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-13`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:15:15Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 38 |
| **Symbols Indexed** | 230 |
| **Graph Edges** | 108 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 600 ms (0.60 s) |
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
git clone --depth 1 https://github.com/hapijs/hapi.git /tmp/repro-BM-0109
smg scan /tmp/repro-BM-0109 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
