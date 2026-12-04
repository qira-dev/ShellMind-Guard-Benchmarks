# Benchmark Report — `BM-0107` (`helmetjs/helmet`)

- **Repository:** [helmetjs/helmet](https://github.com/helmetjs/helmet)
- **Pinned Commit:** [`269f7784beb0`](https://github.com/helmetjs/helmet/commit/269f7784beb0445431d4fc2a44fb02154006ef85)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W4`, `W4-D01-11`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:15:08Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 26 |
| **Symbols Indexed** | 33 |
| **Graph Edges** | 20 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 422 ms (0.42 s) |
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
git clone --depth 1 https://github.com/helmetjs/helmet.git /tmp/repro-BM-0107
smg scan /tmp/repro-BM-0107 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
