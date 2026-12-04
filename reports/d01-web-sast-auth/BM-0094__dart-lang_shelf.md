# Benchmark Report — `BM-0094` (`dart-lang/shelf`)

- **Repository:** [dart-lang/shelf](https://github.com/dart-lang/shelf)
- **Pinned Commit:** [`ec6c15dcad7b`](https://github.com/dart-lang/shelf/commit/ec6c15dcad7bedbde00d6c356bded07608834bd6)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B02` (Wave `W3`, `W3-D01-34`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:13:47Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 25 |
| **Symbols Indexed** | 111 |
| **Graph Edges** | 73 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 220 ms (0.22 s) |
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
git clone --depth 1 https://github.com/dart-lang/shelf.git /tmp/repro-BM-0094
smg scan /tmp/repro-BM-0094 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
