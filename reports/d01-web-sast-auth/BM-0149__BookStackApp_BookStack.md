# Benchmark Report — `BM-0149` (`BookStackApp/BookStack`)

- **Repository:** [BookStackApp/BookStack](https://github.com/BookStackApp/BookStack)
- **Pinned Commit:** [`a2228ecc0f3a`](https://github.com/BookStackApp/BookStack/commit/a2228ecc0f3a643ab6951430e4c54fd50343bc11)
- **Domain:** `D01` — Web / App SAST & Auth
- **Batch / Wave Origin:** `B03` (Wave `W5`, `W5-D01-08`)
- **Target Category:** `prod`
- **Engine:** `ShellMind Guard v3.0.9` (SHA256: `d3da70a427a9f9ba...`)
- **Scanned At (UTC):** `2026-12-04T20:27:01Z`
- **Status:** `ok`

## Scan Telemetry

| Metric | Value |
| :--- | :---: |
| **Files Scanned** | 55 |
| **Symbols Indexed** | 294 |
| **Graph Edges** | 301 |
| **Entry Routes** | 0 |
| **Wall-Clock Duration** | 424 ms (0.42 s) |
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
git clone --depth 1 https://github.com/BookStackApp/BookStack.git /tmp/repro-BM-0149
smg scan /tmp/repro-BM-0149 --json
```

> **Responsible Disclosure Notice:** This benchmark report intentionally publishes aggregate telemetry and Rule-ID counts only—never raw third-party source snippets, exploit payloads, or sensitive values.
